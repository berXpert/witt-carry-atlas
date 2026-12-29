"""One extra pair and one extra dilation. Keep cap arithmetic signed 64-bit."""
import subprocess,sys
s=subprocess.check_output([sys.executable,'-B','../cost38/routes.py','21','emit'],text=True)
for a,b in [('20:21','21:22'),('digit[43]','digit[45]'),('[22]','[23]'),('power(20-d)','power(21-d)'),('41-','43-'),('42-','44-'),('21-j','22-j'),('21-i','22-i'),('int,20>','int,21>'),('<20','<21'),('k=19','k=20'),('j=19','j=20'),('j<=18','j<=19'),('387420489','1162261467'),('d<=9','d<=15'),('<<d<<tied','<<char(48+d)<<tied')]:
    assert a in s,a
    s=s.replace(a,b)
print(s)
