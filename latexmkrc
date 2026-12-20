# پورے متن، درسی کتاباں تے حصیاں لئی latexmk دیاں ترتیباں
$pdf_mode = 4;

# زبان دا کوڈ PDF دے ناں وچ جوڑیا جاندا اے: open-logic-complete-pnb.pdf
$jobname = '%A-pnb';

# درسی کتاباں دیاں اصطلاحاں دی لسٹ
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
