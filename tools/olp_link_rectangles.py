#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import collections, copy, json, re
import datetime, gzip, os, subprocess, sys, tempfile
from pypdf.generic import ContentStream
from fractions import Fraction as F
from pathlib import Path
import fitz, pypdf
import olp_link_pdf as base
import olp_link_curves as foreign
from olp_link_geometry import Geometry, page_glyphs, contains, overlaps, outward, rat, rect, corners, segments

def separation(glyph, box):
    curves = [(ci, si, tuple(base.point(q, glyph['matrix']) for q in pts)) for ci, si, pts in segments(glyph['outline'])]
    if glyph['render'] == 0 and all(len(pts) <= 3 for ci, si, pts in curves):
        relation = foreign.strict_curve_separation(curves, box)
        good = relation['status'] == 'ALL_CURVES_STRICTLY_SEPARATED_FROM_CLOSED_STRIP' and relation['exact_center_winding']['nonzero_winding_number'] == 0
    else:
        relation = {'status': 'CURRENT_STROKE_OR_CUBIC_FOREIGN_INTERSECTION_REQUIRES_REFINEMENT'}
        good = False
    return good, relation


def glyph_plan(pdf, first=1, last=None, observer=None):
    reader, document = pypdf.PdfReader(pdf), fitz.open(pdf)
    geometry = Geometry(reader, document)
    pages, pending, proposals, counts = [], [], [], collections.Counter()
    for physical in range(first, (len(document) if last is None else last)+1):
        native, scopes = [], collections.defaultdict(list)
        media = [F(str(x)) for x in reader.pages[physical-1].mediabox]
        for ref in reader.pages[physical-1].get('/Annots', []):
            a = ref.get_object()
            if a.get('/Subtype') != '/Link':
                continue
            row = {'xref': ref.idnum, 'scope_id': int(a['/OLPLinkScopeID']),
                   'rect': [F(str(x)) for x in a['/Rect']], 'owned': []}
            native.append(row)
            scopes[row['scope_id']].append(row)
        geometry.linear_cache.clear()
        glyphs, page_row = page_glyphs(reader, document, physical, geometry)
        counts['glyphs'] += len(glyphs)
        counts['original_link_rectangles'] += len(native)
        for glyph in glyphs:
            if glyph['scope'] is None:
                continue
            counts['linked_glyphs'] += 1
            assert glyph['scope'] in scopes
            if glyph['bounds'] is None:
                counts['linked_glyphs_without_painted_outline'] += 1
                continue
            box = glyph['bounds']
            def distance(a):
                r = a['rect']
                return (max(r[0]-box[2], box[0]-r[2], F(0))**2 + max(r[1]-box[3], box[1]-r[3], F(0))**2,
                        (r[0]+r[2]-box[0]-box[2])**2 + (r[1]+r[3]-box[1]-box[3])**2)
            chosen = min(scopes[glyph['scope']], key=distance)
            chosen['owned'].append(glyph)
        page_proposals = []
        for a in native:
            if not a['owned']:
                pending.append({'physical_page': physical, 'annotation_xref': a['xref'],
                                'scope_id': a['scope_id'], 'status': 'NO_OWNED_PAINTED_GLYPH'})
                continue
            bound = outward(rect([point for glyph in a['owned'] for point in corners(glyph['bounds'])]))
            candidates = []
            for glyph in glyphs:
                if glyph['scope'] == a['scope_id'] or glyph['bounds'] is None or not overlaps(glyph['bounds'], bound):
                    continue
                good, relation = separation(glyph, bound)
                candidates.append({'foreign_glyph_ordinal': glyph['ordinal'], 'foreign_scope': glyph['scope'],
                                   'font_xref': glyph['font'].xref, 'character_code': glyph['code'],
                                   'render_mode': int(glyph['render']), 'exact_disjoint': good, 'relation': relation})
            # Only a grouped rectangle that actually has unresolved foreign ink
            # is replaced by its explicit per-glyph enclosure family.
            groups = [(a['owned'], bound)] if all(q['exact_disjoint'] for q in candidates) else [([g], outward(g['bounds'])) for g in a['owned']]
            for group, box in groups:
                relatives = []
                for glyph in glyphs:
                    if glyph['scope'] == a['scope_id'] or glyph['bounds'] is None or not overlaps(glyph['bounds'], box):
                        continue
                    good, relation = separation(glyph, box)
                    row = {'foreign_glyph_ordinal': glyph['ordinal'], 'foreign_scope': glyph['scope'],
                           'font_xref': glyph['font'].xref, 'character_code': glyph['code'],
                           'render_mode': int(glyph['render']), 'exact_disjoint': good, 'relation': relation}
                    relatives.append(row)
                    if not good:
                        pending.append({'physical_page': physical, 'annotation_xref': a['xref'],
                                        'scope_id': a['scope_id'], **row})
                inside = contains(media, box)
                if not inside:
                    pending.append({'physical_page': physical, 'annotation_xref': a['xref'], 'status': 'OUTSIDE_PAGE'})
                assert all(contains(box, g['bounds']) for g in group)
                row = {'piece_id': len(proposals)+1, 'physical_page': physical, 'scope_id': a['scope_id'],
                       'action_xref': a['xref'], 'original_rect': rat(a['rect']), 'rect': rat(box),
                       'owned_glyph_ordinals': [g['ordinal'] for g in group],
                       'every_owned_glyph_enclosure_contained': True, 'inside_page': inside,
                       'foreign_glyph_candidates': relatives,
                       'grouped_original_candidate_foreign_relations': candidates if len(groups)>1 else []}
                proposals.append(row)
                page_proposals.append(row['piece_id'])
        page_row['proposed_piece_ids'] = page_proposals
        pages.append(page_row)
        if observer is not None:
            observer(physical, reader, geometry, pages, pending, proposals, counts)
        if physical % 50 == 0:
            print(json.dumps({'page': physical, 'pages': len(document), 'pending': len(pending)}), flush=True)
    report = {'counts': dict(counts), 'proposed_rectangles': proposals, 'all_page_ownership_relations': pages,
              'unresolved': pending, 'all_glyphs_covered_and_foreign_ink_disjoint': not pending,
              'embedded_fonts': [font.meta for font in geometry.fonts.values()]}
    document.close()
    return report

def decimal(value):
    q = F(*value)
    assert (q*1000).denominator == 1
    n = int(q*1000)
    sign = '-' if n < 0 else ''
    n = abs(n)
    return sign + str(n//1000) + '.' + str(n%1000).zfill(3)


def apply(source, target, plan):
    assert plan['all_glyphs_covered_and_foreign_ink_disjoint']
    original_bytes = Path(source).read_bytes()
    Path(target).write_bytes(original_bytes)
    document = fitz.open(target)
    original_objects = {xref: document.xref_object(xref) for xref in range(1, document.xref_length())}
    original_streams = {xref: base.dig(document.xref_stream_raw(xref)) for xref in original_objects if document.xref_is_stream(xref)}
    original_pages = {page.xref: document.xref_get_key(page.xref, 'Annots') for page in document}
    modified, added, actual = set(), [], []
    for row in plan['proposed_rectangles']:
        old = row['action_xref']
        body = original_objects[old]
        literal_rect = '[' + ' '.join(decimal(x) for x in row['rect']) + ']'
        successor, count = re.subn(r'/Rect\s*\[[^\]]*\]', '/Rect ' + literal_rect, body)
        assert count == 1
        first = old not in modified
        xref = old if first else document.get_new_xref()
        document.update_object(xref, successor)
        if first:
            modified.add(old)
        else:
            page = document[row['physical_page']-1]
            kind, annots = document.xref_get_key(page.xref, 'Annots')
            if kind == 'xref':
                annots = document.xref_object(int(annots.split()[0]))
                kind = 'array'
            assert kind == 'array' and annots.endswith(']')
            document.xref_set_key(page.xref, 'Annots', annots[:-1] + ' ' + str(xref) + ' 0 R]')
            added.append({'physical_page': row['physical_page'], 'xref': xref})
        old_literal = re.search(r'/Rect\s*\[[^\]]*\]', body)[0]
        after_body = document.xref_object(xref)
        inverse, count = re.subn(r'/Rect\s*\[[^\]]*\]', lambda match: old_literal, after_body)
        assert count == 1 and inverse == body
        assert document.xref_get_key(xref, 'OLPLinkScopeID') == ('int', str(row['scope_id']))
        actual.append({'piece_id': row['piece_id'], 'physical_page': row['physical_page'],
                       'original_xref': old, 'output_xref': xref, 'same_original_xref': first,
                       'old_literal_Rect_field': old_literal, 'new_literal_Rect_field': re.search(r'/Rect\s*\[[^\]]*\]', after_body)[0],
                       'old_annotation_object_sha256': base.dig(body.encode()),
                       'new_annotation_object_sha256': base.dig(after_body.encode()),
                       'every_other_annotation_field_exact': True, 'complete_annotation_object_inverse_equal': True})
    assert modified == {r['action_xref'] for r in plan['proposed_rectangles']}
    document.saveIncr()
    document.close()
    assert Path(target).read_bytes()[:len(original_bytes)] == original_bytes
    before, after = fitz.open(source), fitz.open(target)
    assert len(before) == len(after)
    changed_pages = {before[r['physical_page']-1].xref for r in added}
    assert all(after.xref_object(x) == body for x, body in original_objects.items() if x not in modified | changed_pages)
    assert all(base.dig(after.xref_stream_raw(x)) == digest for x, digest in original_streams.items())
    page_rows = []
    for index, (a, b) in enumerate(zip(before, after), 1):
        pa = a.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        pb = b.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        assert (pa.width, pa.height, pa.n) == (pb.width, pb.height, pb.n) and pa.samples == pb.samples
        assert a.get_text() == b.get_text() and a.get_texttrace() == b.get_texttrace()
        assert a.get_bboxlog() == b.get_bboxlog()
        old_links, new_links = a.get_links(), b.get_links()
        count = sum(r['physical_page'] == index for r in added)
        assert len(new_links) == len(old_links) + count
        inverse_fields = []
        for old_link, new_link in zip(old_links, new_links):
            assert old_link['xref'] == new_link['xref']
            inverse = dict(new_link)
            inverse['from'] = old_link['from']
            assert inverse == old_link
            inverse_fields.append({'xref': old_link['xref'],
                                   'before_from_float_hex': [x.hex() for x in old_link['from']],
                                   'after_from_float_hex': [x.hex() for x in new_link['from']],
                                   'every_other_link_field_equal': True})
        page_rows.append({'physical_page': index, 'every_RGB_byte_equal': True,
                          'every_text_texttrace_and_paint_bbox_field_equal': True,
                          'original_links': len(old_links), 'added_links': count,
                          'original_link_Rect_field_inverses': inverse_fields,
                          'RGB_sha256': base.dig(pa.samples)})
    before.close()
    after.close()
    return {'all_rectangle_changes': actual, 'all_page_fields': page_rows,
            'all_original_stream_bytes_equal': True, 'all_unselected_original_object_fields_equal': True,
            'exact_original_file_prefix_bytes': len(original_bytes),
            'original_page_Annots_fields': {str(k): v for k, v in original_pages.items()},
            'file_inverse': 'Truncate the appended incremental update at the recorded original byte length.',
            'annotation_inverse': 'For each selected original xref, restore its recorded literal Rect field. Every other dictionary field and each original annotation action remains exact.'}


def direct_array(reader, reference, key, expected, default=None):
    """Read the literal object field; independently compare every numeric value."""
    assert reference.generation == 0 and reference.idnum in reader.xref[0]
    offset = reader.xref[0][reference.idnum]
    stream = reader.stream
    at = stream.tell()
    stream.seek(offset)
    data = stream.read(65536)
    stream.seek(at)
    header = re.match(rb'\s*' + str(reference.idnum).encode() + rb'\s+0\s+obj\s*', data)
    assert header
    end = re.search(rb'\bstream\r?\n', data)
    assert end
    dictionary = data[header.end():end.start()]
    matches = list(re.finditer(re.escape(key.encode()) + rb'\s*(\[[^\]]*\])', dictionary))
    if not matches:
        assert default is not None and key not in reference.get_object()
        return tuple(default), {'field': key, 'absent_literal_field_uses_specified_default': rat(default)}
    assert len(matches) == 1
    match = matches[0]
    literal = match[1]
    token = base.Lexer(literal).token()
    assert token['type'] == 'array' and token['interval'] == [0, len(literal)]
    numbers = tuple(base.comparable(token))
    assert len(numbers) == expected and all(isinstance(q, F) for q in numbers)
    independent = tuple(F(str(q)) for q in reference.get_object()[key])
    assert numbers == independent
    start = offset + header.end() + match.start(1)
    return numbers, {'field': key, 'literal_ascii': literal.decode('ascii'),
                     'pdf_byte_interval': [start, start+len(literal)],
                     'literal_sha256': base.dig(literal),
                     'every_number_matches_independent_dictionary_decoder': True}


def checked_operations(raw, independent):
    operations = list(base.Lexer(raw).operations())
    assert len(operations) == len(independent)
    for (operands, token), (values, operator) in zip(operations, independent):
        assert token['value'] == operator.decode('ascii')
        assert [base.comparable(q) for q in operands] == [base.pypdf_value(q) for q in values]
    return operations


def page_graphics(reader, physical):
    page = reader.pages[physical-1]
    raw = page.get_contents().get_data()
    operations = checked_operations(raw, ContentStream(page.get_contents(), reader).operations)
    ctm, stack, marked, graphics = base.IDENTITY, [], [], []
    for operands, token in operations:
        operator = token['value']
        values = [base.comparable(q) for q in operands]
        if operator == 'q':
            stack.append(ctm)
        elif operator == 'Q':
            ctm = stack.pop()
        elif operator == 'cm':
            ctm = base.multiply(tuple(values), ctm)
        elif operator == 'BDC':
            assert len(values) == 2
            if values[0] == '/OLPLink':
                assert set(values[1]) == {'/ID'}
                marked.append(('link', int(values[1]['/ID'])))
            else:
                assert values[0] == '/Span' and set(values[1]) == {'/ActualText'}
                marked.append(('ActualText', None))
        elif operator == 'EMC':
            marked.pop()
        elif operator == 'Do':
            assert len(values) == 1
            reference = page['/Resources']['/XObject'].raw_get(values[0])
            obj = reference.get_object()
            scopes = [sid for kind, sid in marked if kind == 'link']
            assert len(scopes) <= 1
            scope = scopes[0] if scopes else None
            subtype = str(obj['/Subtype'])
            relation = {'graphic_ordinal': len(graphics), 'xref': reference.idnum,
                        'resource_name': values[0], 'scope_id': scope, 'subtype': subtype,
                        'Do_operator_byte_interval': token['interval'], 'page_ctm': rat(ctm)}
            if subtype == '/Form':
                assert int(obj.get('/FormType', 1)) == 1
                bbox, bbox_relation = direct_array(reader, reference, '/BBox', 4)
                matrix, matrix_relation = direct_array(reader, reference, '/Matrix', 6, base.IDENTITY)
                assert bbox[0] < bbox[2] and bbox[1] < bbox[3]
                form_raw = obj.get_data()
                form_operations = checked_operations(form_raw, ContentStream(obj, reader).operations)
                assert not any(token['value'] in ['BT', 'Tf', 'Tj', 'TJ', 'Do', 'BI'] for operands, token in form_operations)
                paints = [token['value'] for operands, token in form_operations if token['value'] in ['S', 's', 'f', 'F', 'f*', 'B', 'B*', 'b', 'b*']]
                assert paints
                transform = base.multiply(matrix, ctm)
                bounds = rect([base.point(q, transform) for q in corners(bbox)])
                relation.update({'form_bbox': rat(bbox), 'form_matrix': rat(matrix),
                                 'literal_fields': [bbox_relation, matrix_relation],
                                 'form_to_page_transform': rat(transform),
                                 'decoded_form_stream_sha256': base.dig(form_raw),
                                 'form_operators': len(form_operations), 'form_paint_operators': paints,
                                 'every_form_operand_matches_independent_decoder': True,
                                 'paint_enclosure_basis': 'PDF Reference 1.3, section 4.9, printed pages 264-266: Do concatenates the Form Matrix and clips all Form paint to the literal BBox.'})
            else:
                assert subtype == '/Image'
                bounds = rect([base.point(q, ctm) for q in corners([F(0), F(0), F(1), F(1)])])
                relation.update({'image_width': int(obj['/Width']), 'image_height': int(obj['/Height']),
                                 'paint_enclosure_basis': 'PDF Reference 1.3, section 4.8.3, image samples map into the unit square in user space.'})
            relation['paint_enclosure'] = rat(bounds)
            graphics.append({'scope': scope, 'bounds': bounds, 'relation': relation})
    assert not stack and not marked
    return graphics, {'physical_page': physical, 'content_sha256': base.dig(raw),
                      'operators': len(operations), 'every_literal_operand_matches_independent_decoder': True,
                      'graphics': [g['relation'] for g in graphics]}


def extend_graphic_plan(pdf, report):
    """Keep every glyph proposal and add only separately audited owned XObject paint."""
    import fitz
    reader, document = pypdf.PdfReader(pdf), fitz.open(pdf)
    geometry = Geometry(reader, document)
    extra_pending, resolved, added, page_rows, graphic_candidates = [], [], [], [], []
    original_pending = copy.deepcopy(report['unresolved'])
    for physical in range(1, len(document)+1):
        graphics, relation = page_graphics(reader, physical)
        if not graphics:
            continue
        assert relation['content_sha256'] == report['all_page_ownership_relations'][physical-1]['content_sha256']
        page_rows.append(relation)
        media = [F(str(x)) for x in reader.pages[physical-1].mediabox]
        existing = [r for r in report['proposed_rectangles'] if r['physical_page'] == physical]
        # Every previously accepted glyph rectangle is also checked against every
        # foreign XObject enclosure on its own page. Unresolved intersections stay open.
        for piece in existing:
            box = [F(*q) for q in piece['rect']]
            for graphic in graphics:
                if graphic['scope'] == piece['scope_id'] or not overlaps(box, graphic['bounds']):
                    continue
                row = {'physical_page': physical, 'piece_id': piece['piece_id'],
                       'annotation_xref': piece['action_xref'], 'scope_id': piece['scope_id'],
                       'foreign_graphic_ordinal': graphic['relation']['graphic_ordinal'],
                       'foreign_graphic_xref': graphic['relation']['xref'],
                       'status': 'FOREIGN_GRAPHIC_ENCLOSURE_INTERSECTION_REQUIRES_REFINEMENT'}
                graphic_candidates.append(row)
                extra_pending.append(row)
        linked = [g for g in graphics if g['scope'] is not None]
        if not linked:
            continue
        glyphs, glyph_relation = page_glyphs(reader, document, physical, geometry)
        assert glyph_relation['content_sha256'] == relation['content_sha256']
        native = []
        for ref in reader.pages[physical-1].get('/Annots', []):
            annotation = ref.get_object()
            if annotation.get('/Subtype') == '/Link':
                native.append({'xref': ref.idnum, 'scope_id': int(annotation['/OLPLinkScopeID']),
                               'rect': [F(str(q)) for q in annotation['/Rect']]})
        for graphic in linked:
            scope, bounds = graphic['scope'], graphic['bounds']
            owners = [a for a in native if a['scope_id'] == scope]
            assert owners
            def distance(a):
                r = a['rect']
                return (max(r[0]-bounds[2], bounds[0]-r[2], F(0))**2 + max(r[1]-bounds[3], bounds[1]-r[3], F(0))**2,
                        (r[0]+r[2]-bounds[0]-bounds[2])**2 + (r[1]+r[3]-bounds[1]-bounds[3])**2)
            owner = min(owners, key=distance)
            matching = [r for r in existing if r['action_xref'] == owner['xref']]
            contained = [r['piece_id'] for r in matching if contains([F(*q) for q in r['rect']], bounds)]
            if contained:
                graphic['relation']['covered_by_existing_piece_ids'] = contained
                continue
            box = outward(bounds)
            foreign_glyphs, foreign_graphics = [], []
            for glyph in glyphs:
                if glyph['scope'] == scope or glyph['bounds'] is None or not overlaps(glyph['bounds'], box):
                    continue
                good, proof = separation(glyph, box)
                row = {'foreign_glyph_ordinal': glyph['ordinal'], 'foreign_scope': glyph['scope'],
                       'font_xref': glyph['font'].xref, 'character_code': glyph['code'],
                       'render_mode': int(glyph['render']), 'exact_disjoint': good, 'relation': proof}
                foreign_glyphs.append(row)
                if not good:
                    extra_pending.append({'physical_page': physical, 'annotation_xref': owner['xref'], 'scope_id': scope, **row})
            for other in graphics:
                if other['scope'] == scope or not overlaps(other['bounds'], box):
                    continue
                row = {'foreign_graphic_ordinal': other['relation']['graphic_ordinal'],
                       'foreign_graphic_xref': other['relation']['xref'],
                       'status': 'FOREIGN_GRAPHIC_ENCLOSURE_INTERSECTION_REQUIRES_REFINEMENT'}
                foreign_graphics.append(row)
                extra_pending.append({'physical_page': physical, 'annotation_xref': owner['xref'], 'scope_id': scope, **row})
            inside = contains(media, box)
            if not inside:
                extra_pending.append({'physical_page': physical, 'annotation_xref': owner['xref'], 'status': 'OUTSIDE_PAGE'})
            assert contains(box, bounds)
            row = {'piece_id': len(report['proposed_rectangles'])+1, 'physical_page': physical, 'scope_id': scope,
                   'action_xref': owner['xref'], 'original_rect': rat(owner['rect']), 'rect': rat(box),
                   'owned_glyph_ordinals': [], 'owned_graphic_ordinals': [graphic['relation']['graphic_ordinal']],
                   'every_owned_glyph_enclosure_contained': True, 'every_owned_graphic_enclosure_contained': True,
                   'inside_page': inside, 'foreign_glyph_candidates': foreign_glyphs,
                   'foreign_graphic_candidates': foreign_graphics, 'grouped_original_candidate_foreign_relations': []}
            report['proposed_rectangles'].append(row)
            report['all_page_ownership_relations'][physical-1]['proposed_piece_ids'].append(row['piece_id'])
            existing.append(row)
            added.append(row['piece_id'])
            candidate = {'physical_page': physical, 'annotation_xref': owner['xref'], 'scope_id': scope, 'status': 'NO_OWNED_PAINTED_GLYPH'}
            if candidate in report['unresolved']:
                report['unresolved'].remove(candidate)
                resolved.append({'literal_predecessor_pending': candidate, 'successor_piece_id': row['piece_id'],
                                 'owned_graphic_relation': graphic['relation']})
    report['unresolved'].extend(extra_pending)
    report['all_glyphs_covered_and_foreign_ink_disjoint'] = not report['unresolved']
    report['graphic_paint_relation'] = {'all_nonempty_page_graphic_censuses': page_rows,
                                       'all_original_pending_rows': original_pending,
                                       'resolved_pending_rows': resolved, 'new_piece_ids': added,
                                       'foreign_graphic_candidates_against_existing_glyph_rectangles': graphic_candidates,
                                       'all_linked_XObject_enclosures_covered': not extra_pending}
    document.close()
    return report



def plan(pdf, execution=None, worker_directory=None):
    if execution is None:
        execution = {}
    report = chunked_glyph_plan(pdf, execution, worker_directory)
    assert execution['evaluated_pages'] == execution['complete_marked_pdf_pages']
    assert execution['graphic_extension_calls'] == 0
    execution['parent_before_single_graphic_extension_memory'] = chunk_memory()
    execution['graphic_extension_calls_started'] = 1
    result = extend_graphic_plan(pdf, report)
    execution['graphic_extension_calls'] = 1
    execution['parent_after_single_graphic_extension_memory'] = chunk_memory()
    execution['pending_after_graphic_extension'] = len(result['unresolved'])
    execution['utc_completed'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    directory = Path(worker_directory) if worker_directory is not None else Path(pdf).parent / execution['worker_directory_name']
    chunk_write_json(directory / 'EXECUTION.json', execution)
    return result

# SPDX-License-Identifier: MIT
# This exact body is appended to the retained rectangles helper by the producer.


def chunk_memory():
    result = {'proc_status_available': False}
    path = Path('/proc/self/status')
    if path.is_file():
        result['proc_status_available'] = True
        for line in path.read_text().splitlines():
            if line.startswith(('VmRSS:', 'VmHWM:', 'VmData:')):
                key, amount, unit = line.split(); assert unit == 'kB'
                result[key[:-1] + '_bytes'] = int(amount) * 1024
    return result


def chunk_encoded(value, canonical=False):
    return json.dumps(value, ensure_ascii=True, separators=(',', ':'), sort_keys=canonical).encode()


def chunk_write_json(path, value):
    raw = chunk_encoded(value) + b'\n'
    path = Path(path)
    temporary = path.with_name(path.name + '.writing')
    assert not temporary.exists()
    temporary.write_bytes(raw)
    assert temporary.read_bytes() == raw
    os.replace(temporary, path)


def chunk_worker(pdf, first, last, report_path, metadata_path):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    original_constructor = base.Font.__init__
    initial_metadata, font_order, observations = {}, [], []

    def checked_constructor(self, xref, reader, document):
        original_constructor(self, xref, reader, document)
        assert self.meta['literal_integer_widths'] is self.widths
        assert all(type(key) is int for key in self.widths)
        assert xref not in initial_metadata
        initial_metadata[xref] = chunk_encoded(self.meta)
        font_order.append(xref)

    def observe(physical, reader, geometry, pages, pending, proposals, counts):
        assert list(geometry.fonts) == font_order
        for xref, font in geometry.fonts.items():
            assert chunk_encoded(font.meta) == initial_metadata[xref]
            assert font.meta['literal_integer_widths'] is font.widths
            assert all(type(key) is int for key in font.widths)
        observations.append({'physical_page': physical, 'memory': chunk_memory(),
            'retained_page_rows': len(pages), 'retained_proposals': len(proposals),
            'retained_pending_rows': len(pending), 'counts_in_first_encounter_order': list(counts.items()),
            'linear_cache_entries': len(geometry.linear_cache), 'font_objects': len(geometry.fonts),
            'font_outline_cache_entries': sum(len(font.points) for font in geometry.fonts.values()),
            'reader_resolved_objects': len(reader.resolved_objects),
            'reader_stored_stream_bytes': sum(len(raw) for obj in reader.resolved_objects.values()
                                               if isinstance((raw := getattr(obj, '_data', None)), bytes)),
            'all_current_font_metadata_equal_complete_constructor_bytes': True})

    base.Font.__init__ = checked_constructor
    initial_memory = chunk_memory()
    try:
        report = glyph_plan(pdf, first, last, observe)
    finally:
        base.Font.__init__ = original_constructor
    assert [row['physical_page'] for row in report['all_page_ownership_relations']] == list(range(first, last + 1))
    assert [row['xref'] for row in report['embedded_fonts']] == font_order
    assert [row['piece_id'] for row in report['proposed_rectangles']] == list(range(1, len(report['proposed_rectangles']) + 1))
    raw = chunk_encoded(report)
    Path(report_path).write_bytes(gzip.compress(raw, mtime=0))
    metadata = {'started': started, 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'range': [first, last], 'complete_marked_pdf_sha256': base.dig(Path(pdf).read_bytes()),
        'worker_program_sha256': base.dig(Path(__file__).read_bytes()),
        'report_name': Path(report_path).name, 'report_sha256': base.dig(Path(report_path).read_bytes()),
        'report_uncompressed_bytes': len(raw), 'report_uncompressed_sha256': base.dig(raw),
        'initial_memory': initial_memory, 'final_memory': chunk_memory(), 'observations': observations,
        'ordered_font_xrefs': font_order,
        'constructor_metadata_ordered_sha256': {str(key): base.dig(value) for key, value in initial_metadata.items()},
        'counts': report['counts'], 'pending': len(report['unresolved']), 'graphic_extension_calls': 0}
    chunk_write_json(metadata_path, metadata)


def chunk_read(report_path, metadata_path):
    metadata = json.loads(Path(metadata_path).read_bytes())
    compressed = Path(report_path).read_bytes()
    assert base.dig(compressed) == metadata['report_sha256']
    raw = gzip.decompress(compressed)
    assert len(raw) == metadata['report_uncompressed_bytes'] and base.dig(raw) == metadata['report_uncompressed_sha256']
    report = json.loads(raw)
    assert set(report) == {'counts', 'proposed_rectangles', 'all_page_ownership_relations',
                           'unresolved', 'all_glyphs_covered_and_foreign_ink_disjoint', 'embedded_fonts'}
    for font in report['embedded_fonts']:
        widths = font['literal_integer_widths']
        assert all(str(int(key)) == key for key in widths)
        font['literal_integer_widths'] = {int(key): value for key, value in widths.items()}
    assert chunk_encoded(report) == raw
    assert [font['xref'] for font in report['embedded_fonts']] == metadata['ordered_font_xrefs']
    return report, metadata


def chunked_glyph_plan(pdf, execution=None, worker_directory=None, last=None):
    if execution is None:
        execution = {}
    pdf = Path(pdf)
    with fitz.open(pdf) as document:
        total_pages = len(document)
    limit = total_pages if last is None else last
    assert 1 <= limit <= total_pages
    if worker_directory is None:
        worker_directory = Path(tempfile.mkdtemp(prefix='.olp-link-workers-', dir=pdf.parent))
    else:
        worker_directory = Path(worker_directory)
        worker_directory.mkdir(parents=True, exist_ok=True)
    assert not any(worker_directory.iterdir())
    execution.update({'utc_started': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'complete_marked_pdf_sha256': base.dig(pdf.read_bytes()), 'complete_marked_pdf_pages': total_pages,
        'evaluated_pages': limit, 'worker_directory_name': worker_directory.name,
        'worker_program_sha256': base.dig(Path(__file__).read_bytes()),
        'chunk_size': 32, 'chunks': [], 'parent_initial_memory': chunk_memory(),
        'graphic_extension_calls': 0})
    progress = worker_directory / 'EXECUTION.json'
    chunk_write_json(progress, execution)
    pages, proposals, pending, fonts = [], [], [], []
    counts = collections.Counter()
    font_by_xref = {}
    for first in range(1, limit + 1, 32):
        end = min(first + 31, limit)
        stem = f'{first:04d}-{end:04d}'
        report_path = worker_directory / (stem + '-GLYPH_REPORT.json.gz')
        metadata_path = worker_directory / (stem + '-METADATA.json')
        command = [sys.executable, '-B', str(Path(__file__)), '--glyph-worker', str(pdf),
                   str(first), str(end), str(report_path), str(metadata_path)]
        closed = subprocess.run(command)
        entry = {'range': [first, end], 'exit_code': closed.returncode,
                 'closed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 'parent_before_chunk_merge_memory': chunk_memory()}
        execution['chunks'].append(entry)
        chunk_write_json(progress, execution)
        assert closed.returncode == 0, ('glyph-worker', first, end, closed.returncode)
        report, metadata = chunk_read(report_path, metadata_path)
        assert metadata['complete_marked_pdf_sha256'] == execution['complete_marked_pdf_sha256']
        assert metadata['worker_program_sha256'] == execution['worker_program_sha256']
        original = chunk_encoded(report)
        offset = len(proposals)
        for row in report['proposed_rectangles']:
            row['piece_id'] += offset
        for row in report['all_page_ownership_relations']:
            row['proposed_piece_ids'] = [value + offset for value in row['proposed_piece_ids']]
        inverse = copy.deepcopy(report)
        for row in inverse['proposed_rectangles']:
            row['piece_id'] -= offset
        for row in inverse['all_page_ownership_relations']:
            row['proposed_piece_ids'] = [value - offset for value in row['proposed_piece_ids']]
        assert chunk_encoded(inverse) == original
        del inverse, original
        for name, value in report['counts'].items():
            counts[name] += value
        pages.extend(report['all_page_ownership_relations'])
        proposals.extend(report['proposed_rectangles'])
        pending.extend(report['unresolved'])
        font_relations = []
        for local_index, font in enumerate(report['embedded_fonts']):
            xref, raw = font['xref'], chunk_encoded(font)
            is_first = xref not in font_by_xref
            if is_first:
                font_by_xref[xref] = (len(fonts), raw); fonts.append(font)
            else:
                assert font_by_xref[xref][1] == raw
            font_relations.append({'local_font_index': local_index, 'xref': xref,
                'global_font_index': font_by_xref[xref][0], 'first_encounter': is_first,
                'ordered_complete_metadata_sha256': base.dig(raw),
                'repeated_complete_metadata_bytes_equal': not is_first})
        entry.update({'report_name': report_path.name, 'report_sha256': base.dig(report_path.read_bytes()),
            'metadata_name': metadata_path.name, 'metadata_sha256': base.dig(metadata_path.read_bytes()),
            'report_uncompressed_sha256': metadata['report_uncompressed_sha256'],
            'report_uncompressed_bytes': metadata['report_uncompressed_bytes'],
            'worker_initial_memory': metadata['initial_memory'], 'worker_final_memory': metadata['final_memory'],
            'proposal_count_offset': offset,
            'only_translated_locations': ['proposed_rectangles[*].piece_id',
                                         'all_page_ownership_relations[*].proposed_piece_ids[*]'],
            'complete_original_typed_chunk_inverse_equal': True,
            'typed_integer_width_key_transport_inverse_equal': True,
            'font_first_encounter_relations': font_relations,
            'retained_merged_page_rows': len(pages), 'retained_merged_proposals': len(proposals),
            'retained_merged_pending_rows': len(pending), 'parent_after_chunk_merge_memory': chunk_memory()})
        del report, metadata
        chunk_write_json(progress, execution)
        print(json.dumps({'glyph_chunk': [first, end], 'pages': total_pages,
                          'merged_pages': len(pages), 'pending': len(pending)}), flush=True)
    report = {'counts': dict(counts), 'proposed_rectangles': proposals,
        'all_page_ownership_relations': pages, 'unresolved': pending,
        'all_glyphs_covered_and_foreign_ink_disjoint': not pending, 'embedded_fonts': fonts}
    assert [row['physical_page'] for row in pages] == list(range(1, limit + 1))
    assert [row['piece_id'] for row in proposals] == list(range(1, len(proposals) + 1))
    raw = chunk_encoded(report, canonical=True)
    execution.update({'glyph_merge_complete': True, 'glyph_merge_canonical_report_bytes': len(raw),
        'glyph_merge_canonical_report_sha256': base.dig(raw),
        'font_global_first_encounter_xrefs': [font['xref'] for font in fonts],
        'parent_after_complete_glyph_merge_memory': chunk_memory()})
    del raw
    chunk_write_json(progress, execution)
    return report


if __name__ == '__main__':
    assert len(sys.argv) == 7 and sys.argv[1] == '--glyph-worker'
    chunk_worker(Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), Path(sys.argv[5]), Path(sys.argv[6]))
