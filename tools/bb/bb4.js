(function(){
var B=window.BB4=window.BB4||{};
B.opt={k32:10,k:3,maxS:128};
var H=B.H={DIRS:['north','east','south','west','up','down'],OPP:{north:'south',south:'north',east:'west',west:'east',up:'down',down:'up'},BASE:{up:2,north:1,east:1,south:1,west:0,down:0},L:'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'};
H.hs=function(a,b,c){var h=Math.imul(a|0,73856093)^Math.imul(b|0,19349663)^Math.imul(c|0,83492791);h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)%1000;};
H.fr=function(c,d){var f=c.f,t=c.t;
if(d=='north')return {a:2,p:f[2],r:[[f[0],t[0]],[f[1],t[1]]]};
if(d=='south')return {a:2,p:t[2],r:[[f[0],t[0]],[f[1],t[1]]]};
if(d=='west')return {a:0,p:f[0],r:[[f[2],t[2]],[f[1],t[1]]]};
if(d=='east')return {a:0,p:t[0],r:[[f[2],t[2]],[f[1],t[1]]]};
if(d=='down')return {a:1,p:f[1],r:[[f[0],t[0]],[f[2],t[2]]]};
return {a:1,p:t[1],r:[[f[0],t[0]],[f[2],t[2]]]};};
H.dims=function(c,d){var r=H.fr(c,d).r;return [r[0][1]-r[0][0],r[1][1]-r[1][0]];};
H.hid=function(c,d,all){if(c.r)return false;var a=H.fr(c,d);var s=(d=='north'||d=='west'||d=='down')?-1:1;var out=a.p+s*1e-4;var ax=a.a;
for(var i=0;i<all.length;i++){var o=all[i];if(o===c||o.r)continue;
if(out<o.f[ax]-1e-9||out>o.t[ax]+1e-9)continue;
var ok=true;for(var k=0;k<2;k++){var ai=(ax==0)?(k==0?2:1):(ax==1?(k==0?0:2):(k==0?0:1));
if(o.f[ai]>a.r[k][0]+1e-6||o.t[ai]<a.r[k][1]-1e-6){ok=false;break;}}
if(ok)return true;}
return false;};
H.pack=function(list,S){var o=list.slice().sort(function(a,b){return b.h-a.h||b.w-a.w;});var x=0,y=0,rh=0;
for(var i=0;i<o.length;i++){var it=o[i];if(it.w>S)return false;if(x+it.w>S){x=0;y+=rh;rh=0;}if(y+it.h>S)return false;it.x=x;it.y=y;x+=it.w;if(it.h>rh)rh=it.h;}
return true;};
H.rgb=function(h){return [parseInt(h.substr(0,2),16),parseInt(h.substr(2,2),16),parseInt(h.substr(4,2),16)];};
H.paint=function(it,c,e,dt,S){var d=it.d,w=it.w,h=it.h,pat=e[4]||'plain',b=H.BASE[d],cap=(d=='up'||d=='down'),hs=H.hs;
var n=w<=h?w:h,sd=c.n.length;
for(var j=0;j<h;j++)for(var i=0;i<w;i++){var tn=b,k=w<=h?i:j,l=w<=h?j:i;
if(pat=='pole'||pat=='plank'){
if(cap){if(i==0||j==0||i==w-1||j==h-1)tn=b-1;else if(w>=4&&h>=4&&i==(w>>1)&&j==(h>>1))tn=b-2;}
else{if(n>=2){if(k==0)tn=b+1;else if(k==n-1)tn=b-1;}
if(n>=4&&k>0&&k<n-1&&hs(k,l>>2,sd)%4==0)tn=b-1;
if(pat=='plank'&&l%11==10&&k>0)tn=b-1;}}
else if(pat=='grain'){var g=hs(k,l>>3,7)%5;if(g==0)tn=b-1;else if(g==1&&hs(k,l,3)%4==0)tn=b+1;}
else if(pat=='weave'){tn=(((i>>1)+j)&1)?b:b-1;}
else if(pat=='rope'){tn=((i+j)%4<2)?b:b-1;}
else if(pat=='gloss'){if(i+j<=1&&w>=3)tn=b+1;else if(hs(i,j,sd)%11==0)tn=b-1;}
else if(pat=='gan'){var m=w>>1;if(i==m)tn=b+1;else if(((j+Math.abs(i-m))&3)==0)tn=b-1;}
else if(pat=='min'){}
else if(pat=='dom'){var r=hs(i,j,sd);if(r%47==0)tn=b-2;else if(r%13==0)tn=b-1;else if(r%17==0)tn=b+1;}
else if(pat=='bark'){var g=hs(k,0,sd)%5;if(g==0)tn=b-1;else if(g==1)tn=b+1;if(hs(k,l>>1,sd+5)%7==0)tn=b-2;else if(hs(k,l,sd+9)%19==0)tn=b+1;}
else if(pat=='ring'){var X=2*i-(w-1),Y=2*j-(h-1),s=Math.floor(Math.sqrt(X*X+Y*Y));if(s<=1)tn=b-2;else if(((s>>1)&1)==1)tn=b-1;}
else if(pat=='sui'){var r=hs(i,j,sd+(B.F||0)*131);if(r%7==0)tn=b-1;else if(r%5==0)tn=b+1;}
else if(pat=='lua'){var F=B.F||0,tp=(h>>2)+hs(i,F,sd)%((h>>1)+1),eg=Math.min(i,w-1-i);if(eg<2)tp+=(2-eg)*(h>>3);if(j<tp)tn=-9;else tn=Math.min(3,Math.floor((j-tp)*4/Math.max(1,h-tp)));}
else if(pat=='tua'){var F=(B.F||0)&3,am=[0,1,0,-1][F],X=2*i-(w-1),sw=Math.floor(am*2*j/Math.max(1,h-1)+0.5),dx=Math.abs(X-2*sw),ce=Math.floor(h*0.4);if(j<ce){tn=dx<=1?b:-9;if(tn>=0&&j==0)tn=b-1;}else{if(dx<=3){tn=b+((i+j)&1);if(dx==1&&(j&3)==0)tn=b-1;}else tn=-9;}}
else if(pat=='hoa'){var R=(w<h?w:h)-1,X=2*i-(w-1),Y=2*j-(h-1),q=X*X+Y*Y,R2=R*R,ax=X<0?-X:X,ay=Y<0?-Y:Y,df=ax>ay?ax-ay:ay-ax;if(q*100>=R2*100)tn=-9;else if(q*100>=R2*81)tn=b-1;else if(q*100>=R2*56&&q*100<R2*72)tn=b+1;else if(q*100<R2*50&&(ax*100<=R*14||ay*100<=R*14))tn=b+1;else if(q*100<R2*50&&df*100<=R*12)tn=b-1;}
else{var r=hs(i,j,sd);if(r%17==0)tn=b+1;else if(r%13==0)tn=b-1;}
if(tn<-5)continue;
if(pat!='pole'&&pat!='plank'&&pat!='lua'&&pat!='tua'&&w>=4&&h>=4){if(i==0||j==0)tn+=1;else if(i==w-1||j==h-1)tn-=1;}
tn=Math.max(0,Math.min(3,tn));var q=H.rgb(e[tn]);var o=((it.y+j)*S+(it.x+i))*4;dt[o]=q[0];dt[o+1]=q[1];dt[o+2]=q[2];dt[o+3]=255;}};
B.clear=function(){B._dt={};Cube.all.slice().forEach(function(c){c.remove();});Texture.all.slice().forEach(function(t){t.remove();});Canvas.updateAll();};
B.build=function(name,defs,pal,S0){var DIRS=H.DIRS;
var cs=defs.map(function(d){return {n:d[0],f:d[1],t:d[2],m:d[3],r:d[4]||0,s:d[5]||''};});
var S=S0||32,items,ok=false,sc,kk;
while(!ok&&S<=B.opt.maxS){for(kk=20;kk>=(S==32?B.opt.k32:B.opt.k)&&!ok;kk--){sc=kk/20;items=[];
cs.forEach(function(c,ci){DIRS.forEach(function(d){if(c.s.indexOf(d.charAt(0))>=0||H.hid(c,d,cs))return;var q=H.dims(c,d);items.push({c:ci,d:d,w:Math.max(1,Math.round(q[0]*S/16*sc)),h:Math.max(1,Math.round(q[1]*S/16*sc))});});});
ok=H.pack(items,S);}
if(!ok)S*=2;}
if(!ok)return 'KHONG_VUA';
var cv=document.createElement('canvas');cv.width=S;cv.height=S;var x=cv.getContext('2d');var im=x.createImageData(S,S);var dt=im.data;
function mp(c,d){var p=c.m.split('|');var s=d=='up'?(p[1]||p[0]):(d=='down'?(p[2]||p[1]||p[0]):((d=='north'||d=='south')?(p[3]||p[0]):(p[4]||p[0])));return pal[s]||pal[p[0]];}
items.forEach(function(it){H.paint(it,cs[it.c],mp(cs[it.c],it.d),dt,S);});
x.putImageData(im,0,0);
var tex=new Texture({name:name}).fromDataURL(cv.toDataURL('image/png')).add(false);
var u=16/S;
cs.forEach(function(c){var o={name:c.n,from:c.f,to:c.t,autouv:0,faces:{}};
if(c.r){var rr=[0,0,0];rr[c.r[0]]=c.r[1];o.rotation=rr;o.origin=[c.r[2],c.r[3],c.r[4]];}c.o=o;});
items.forEach(function(it){cs[it.c].o.faces[it.d]={uv:[it.x*u,it.y*u,(it.x+it.w)*u,(it.y+it.h)*u]};});
cs.forEach(function(c){var ks=Object.keys(c.o.faces);var cu=new Cube(c.o).init();cu.applyTexture(tex,ks);DIRS.forEach(function(d){if(ks.indexOf(d)<0)cu.faces[d].texture=false;});});
Canvas.updateAll();
return {S:S,dens:Math.round(S/16*sc*100)/100,cubes:cs.length,faces:items.length};};
function r3(v){return Math.round(v*1000)/1000;}
B.export=function(name){var DIRS=H.DIRS,L=H.L;var tex=Texture.all[0];var S=tex.width;
var cv=document.createElement('canvas');cv.width=S;cv.height=S;var x=cv.getContext('2d');x.drawImage(tex.img,0,0);
var im=x.getImageData(0,0,S,S).data,pl=[],mp={},s='',i;
for(i=0;i<S*S;i++){var a=im[i*4+3];var kk=a==0?'0':(im[i*4]+','+im[i*4+1]+','+im[i*4+2]+','+a);
if(!(kk in mp)){mp[kk]=pl.length;var hx=function(v){return ('0'+v.toString(16)).slice(-2);};pl.push(a==0?'00000000':hx(im[i*4])+hx(im[i*4+1])+hx(im[i*4+2])+hx(a));}
s+=L.charAt(mp[kk]);}
var o='',p=0;while(p<s.length){var ch=s.charAt(p),q=p;while(q<s.length&&s.charAt(q)==ch)q++;var rn=q-p;o+=rn>=4?ch+rn:ch.repeat(rn);p=q;}
var els=Cube.all.map(function(c){var ro=0;var r=c.rotation||[0,0,0];if(r[0]||r[1]||r[2]){var ax=r[0]?0:(r[1]?1:2);ro=[ax,r[ax]].concat(c.origin.map(r3));}
var uv=DIRS.map(function(d){var f=c.faces[d];if(!f||f.texture!==tex.uuid)return 0;return f.uv.map(function(v){return r3(v*S/16);});});
return [c.name,c.from.map(r3),c.to.map(r3),ro,uv];});
var js=JSON.stringify({n:name,S:S,px:o,pal:pl,els:els});var cs=0;for(i=0;i<js.length;i++)cs+=js.charCodeAt(i);
return 'CHK='+cs+'\n'+js;};
B.export3=function(name){var r=B.export(name);var js=JSON.parse(r.split('\n')[1]);var els=JSON.stringify(js.els);var e=0,i,k;for(i=0;i<els.length;i++)e+=els.charCodeAt(i);var head=JSON.stringify({n:js.n,S:js.S,pal:js.pal});var c=0;for(i=0;i<head.length;i++)c+=head.charCodeAt(i);var out=['BB3 ECK='+e+' N='+js.els.length+' HK='+c,head];var px=js.px;for(i=0;i<px.length;i+=100){var t=px.substr(i,100),s=0;for(k=0;k<t.length;k++)s+=t.charCodeAt(k);out.push((i/100)+':'+s+':'+t);}return out.join('\n');};
B.export4=function(name){var r=B.export(name);var js=JSON.parse(r.split('\n')[1]);var els=JSON.stringify(js.els);var e=0,i;for(i=0;i<els.length;i++)e+=els.charCodeAt(i);var t=js.px+'|'+JSON.stringify(js.pal);var p=0;for(i=0;i<t.length;i++)p+=t.charCodeAt(i);return 'S='+js.S+' N='+js.els.length+' ECK='+e+' PCK='+p;};
B.decal=function(cn,dirs,url,tn,uv){var cu=Cube.all.filter(function(c){return c.name==cn;})[0];if(!cu)return 'NO_CUBE '+cn;B._dt=B._dt||{};var tex=B._dt[tn];if(!tex){tex=new Texture({name:tn}).fromDataURL(url).add(false);B._dt[tn]=tex;}cu.applyTexture(tex,dirs);dirs.forEach(function(d){cu.faces[d].uv=uv||[0,0,16,16];});Canvas.updateAll();return 'ok';};
window.bbPal={"trevang":["6d6431","998339","c5aa4a","e6cd67","pole"],"trenut":["433e1b","5a5426","6d6431","928034","plain"],"tretam":["928034","c5aa4a","dac659","e9d57a","plank"],"day":["3e3416","5e4c24","7e6834","a08848","rope"],"dattoi":["2b1b12","3b2619","4d3322","5f4430","plain"],"tre":["2a3911","424c17","657329","8a9a3a","pole"],"tresan":["6d6431","928034","c5aa4a","dac659","weave"],"gom":["8e9aa8","b6c1ce","dbe3ec","f6f9fc","plain"],"xanh":["16335e","244b86","3a68ae","6f97d1","plain"]};
return Object.keys(B);})()
