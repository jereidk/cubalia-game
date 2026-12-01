f='Cubalia_patched.html'
s=open(f,encoding='utf-8').read()
old=""" if(V5&&TH>SEA-1&&b!==9&&b!==10){
  const z1=pn(wx/230+4.7,wz/230-6.2,s+80),z2=pn(wx/340-8.9,wz/340+3.3,s+81);
  if(b===0){if(z1>.10)b=17;else if(z2<-.46)b=18}
  else if(b===1||b===2){if(z1>.14)b=17;else if(z2>.34)b=19;else if(z2<-.42)b=18}
  else if((b===4||b===5)&&z2>.40)b=20}"""
new=""" if(V5&&TH>SEA-1&&b!==9&&b!==10){
  const z1=pn(wx/230+4.7,wz/230-6.2,s+80),z2=pn(wx/340-8.9,wz/340+3.3,s+81);
  if(b===0){if(z1>.10)b=17;else if(z2<-.30)b=18}
  else if(b===1||b===2){if(z1>.14)b=17;else if(z2>.30)b=19;else if(z2<-.36)b=18}
  else if(b===7&&z2>.22)b=19;
  else if(b===4||b===5){if(z2>.30)b=20;else if(z2<-.34)b=18}}"""
assert s.count(old)==1, s.count(old)
s=s.replace(old,new)
open(f,'w',encoding='utf-8').write(s)
print('ok')