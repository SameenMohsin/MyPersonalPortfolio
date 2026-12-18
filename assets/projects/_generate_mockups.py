import os
O='assets/projects'
F='font-family="Helvetica,Arial,sans-serif"'
def R(x,y,w,h,f,rx=0,o=1,s=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" opacity="{o}" {s}/>'
def T(x,y,s,z=11,f='#fff',w=400,a='start',o=1): return f'<text x="{x}" y="{y}" {F} font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}" opacity="{o}">{s}</text>'
def C(x,y,r,f,o=1,s=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}" {s}/>'
def L(d,s,w=2,o=1,f='none',x=''): return f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" {x}/>'
def G(x,y,i): return f'<g transform="translate({x},{y})">{i}</g>'
def phone(x,y,bg,inner,w=170,h=360):
    return G(x,y,R(0,0,w,h,'#0c0c0c',28)+R(0,0,w,h,'none',28,1,'stroke="#6b675f" stroke-width="1.5"')+R(5,5,w-10,h-10,bg,24)+inner+R(w/2-24,11,48,11,'#0c0c0c',6))
def browser(x,y,w,h,bg,inner,bar='#e9e4da'):
    return G(x,y,R(0,0,w,h,bg,10,1,'stroke="#00000033"')+R(0,0,w,26,bar,10)+R(0,14,w,12,bar)+C(14,13,4,'#c98a7a')+C(27,13,4,'#d9c07a')+C(40,13,4,'#8fb08a')+R(w*.22,6,w*.56,14,'#ffffff',7,.7)+inner)
def save(name,label,c1,c2,inner):
    s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" role="img" aria-label="{label}">'
       f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
       f'<rect width="640" height="400" fill="url(#g)"/>{C(560,40,150,"#ffffff",.04)}{inner}'
       +T(624,392,'Illustrative mockup',8,'#ffffff',400,'end',.45)+'</svg>')
    open(f'{O}/{name}.svg','w').write(s)
B='stroke="#ddd6c8"'

# 1 Student Hub
ink='#22262b'; pb='#f5f1e8'
rows=''.join(R(16,108+i*58,138,50,'#fff',12,1,B)+C(38,133+i*58,13,c)+T(58,130+i*58,n,10,ink,600)+T(58,144+i*58,i_,8.5,'#8a857b')
  for i,(n,i_,c) in enumerate([('Ayesha Khan','ID  ·  sample','#c9b58b'),('Omar Siddiqui','ID  ·  sample','#9fb0b8'),('Zara Ahmed','ID  ·  sample','#b9a7a0'),('Bilal Raza','ID  ·  sample','#a9b79a')][:4]))
p1=T(18,44,'Student Hub',15,ink,700)+T(18,58,'Directory',9,'#8a857b')+R(16,68,138,26,'#fff',13,1,B)+T(30,85,'Search students',9,'#a39d90')+rows[:0]
rows=''.join(R(16,106+i*56,138,48,'#fff',12,1,B)+C(38,130+i*56,13,c)+T(58,127+i*56,n,10,ink,600)+T(58,141+i*56,'Subjects · 5',8.5,'#8a857b') for i,(n,c) in enumerate([('Ayesha Khan','#c9b58b'),('Omar Siddiqui','#9fb0b8'),('Zara Ahmed','#b9a7a0'),('Bilal Raza','#a9b79a')]))
p1+=rows+C(136,326,17,ink)+T(136,333,'+',20,'#d9c9a0',400,'middle')
chips=''.join(R(16+i*48,246,44,18,'#e8dfca',9)+T(38+i*48,258,s,8,ink,500,'middle') for i,s in enumerate(['OS','DSA','DBMS']))
fld=''.join(T(18,122+i*40,l,8,'#8a857b')+T(18,137+i*40,v,11,ink,600)+R(18,143+i*40,134,1,'#ddd6c8') for i,(l,v) in enumerate([('Name','Ayesha Khan'),('Father name','Sample Name'),('Student ID','Generated ID')]))
p2=T(18,44,'Student details',13,ink,700)+C(85,84,0,'#000')+fld+T(18,236,'Subjects',8,'#8a857b')+chips+R(16,296,64,28,ink,14)+T(48,314,'Edit',10,pb,500,'middle')+R(88,296,66,28,'none',14,1,f'stroke="{ink}"')+T(121,314,'Generate ID',8.5,ink,500,'middle')
p2=p2.replace(C(85,84,0,'#000'),'')
p2+=C(85,76,0,'#000')
save('student-hub','Illustrative Student Hub mobile interface','#20252b','#34404b',phone(150,40,pb,p1)+phone(340,74,pb,p2))

# 2 TasteTogether
pb='#fbf4ee'; ink='#3a2a24'; ac='#b5654a'
def tog(x,y,on): return R(x,y,26,14,ac if on else '#d8cbc3',7)+C(x+(19 if on else 7),y+7,5,'#fff')
nrows=''.join(R(14,70+i*54,142,46,'#fff',12,1,'stroke="#ecdcd2"')+C(34,93+i*54,12,c)+R(54,84+i*54,80,6,ink,3,.8)+R(54,96+i*54,54,5,ink,2.5,.3)+(R(122,100+i*54,26,12,ac,6) if i%2==0 else '') for i,c in enumerate(['#d7a58f','#b8c2a0','#e0c27f','#c9a7b8','#9fb5bb']))
p1=T(18,44,'Notifications',14,ink,700)+R(18,54,50,3,ac,2)+nrows
frows=''.join(C(30,86+i*34,11,c)+R(48,80+i*34,50,6,ink,3,.8)+R(48,91+i*34,34,4,ink,2,.3)+R(112,79+i*34,40,18,ac if i==0 else 'none',9,1,f'stroke="{ac}"')+T(132,91+i*34,'Follow' if i==0 else 'Following',7.5,'#fff' if i==0 else ac,600,'middle') for i,c in enumerate(['#d7a58f','#b8c2a0','#e0c27f']))
prefs=''.join(T(18,222+i*34,l,9.5,ink,500)+tog(126,211+i*34,i!=2) for i,l in enumerate(['New followers','Likes and comments','Weekly digest']))
p2=T(18,44,'Followers',14,ink,700)+frows+T(18,198,'Notification preferences',9,'#8a6a5e',600)+prefs
save('tastetogether','Illustrative TasteTogether mobile interface','#2b2320','#4a352d',phone(150,40,pb,p1)+phone(340,74,pb,p2))

# 3 Lost & Found
cards=''.join(G(18+(i%3)*140,128+(i//3)*100,R(0,0,130,90,'#fff',8,1,'stroke="#e4dfd2"')+R(0,0,130,50,c,8)+R(0,40,130,10,c)+R(8,60,70,6,'#2a2f2d',3,.8)+R(8,72,48,5,'#2a2f2d',2.5,.3)+R(88,58,34,13,'#2f5d54' if i%2 else '#a9703f',6.5)+T(105,68,'Found' if i%2 else 'Lost',7,'#fff',600,'middle')) for i,c in enumerate(['#d8d2c0','#c2cfca','#dcc9b0','#c9c7d6','#d3d9c4','#e0d0c5']))
w=R(0,26,450,38,'#fff')+T(18,50,'Lost &amp; Found',12,'#2a2f2d',700)+T(300,49,'Browse',9,'#6a6f6c')+T(345,49,'Report item',9,'#6a6f6c')+R(398,38,40,16,'#2f5d54',8)+T(418,49,'Sign in',7.5,'#fff',500,'middle')
w+=T(18,92,'Find what was lost on campus',15,'#2a2f2d',700)+R(18,100,290,20,'#fff',10,1,'stroke="#ddd8cb"')+T(30,114,'Search by item or location',8.5,'#a29d90')+R(318,100,50,20,'#2a2f2d',10)+T(343,114,'Search',8.5,'#fff',500,'middle')
save('lost-found','Illustrative Lost and Found web interface','#1f2a2a','#33423f',browser(95,36,450,330,'#f6f3ea',w+cards))

# 4 Navigation
roads=''.join(L(d,'#fff',7,.9) for d in ['M130 90 L450 120','M150 300 L430 40','M200 26 L260 330','M130 220 L450 250','M350 26 L330 330'])+''.join(L(d,'#fff',3,.8) for d in ['M130 150 L450 170','M290 26 L310 330','M130 280 L450 300'])
park=R(318,190,70,44,'#cfd8bd',8)+R(150,50,60,40,'#cfd8bd',8)+R(380,60,50,36,'#cbd6dc',8)
route=L('M170 290 L230 245 L270 190 L330 168 L410 96','#1f2a36',4,1,'none','stroke-dasharray="1 0"')
mk=C(170,290,7,'#fff',1,'stroke="#1f2a36" stroke-width="3"')+C(410,96,8,'#b4975a')+C(410,96,3,'#fff')
panel=R(0,26,124,304,'#fff')+T(14,50,'Navigation',11,'#1f2a36',700)+T(14,70,'From',7.5,'#8b8f93')+R(14,75,96,20,'#f2f0ea',6)+T(22,88,'Library',8.5,'#1f2a36')+T(14,112,'To',7.5,'#8b8f93')+R(14,117,96,20,'#f2f0ea',6)+T(22,130,'Main gate',8.5,'#1f2a36')+R(14,150,96,24,'#1f2a36',12)+T(62,166,'Find route',9,'#fff',500,'middle')+R(14,188,96,1,'#e5e2da')+T(14,208,'Route summary',8,'#8b8f93')+R(14,216,70,6,'#1f2a36',3,.7)+R(14,228,50,5,'#1f2a36',2.5,.3)
save('navigation-system','Illustrative navigation system web interface','#1d252d','#34424f',browser(95,36,450,330,'#e9e5d9',R(124,26,326,304,'#e9e5d9')+park+roads+route+mk+panel))

# 5 Nimbus
pb='#3d5f7e'
hr=''.join(R(14+i*30,238,27,70,'#ffffff',13,.12)+T(27.5+i*30,256,t,7.5,'#fff',400,'middle',.8)+C(27.5+i*30,276,6,'#f1d9a0' if i%2==0 else '#dfe7ee',.95)+T(27.5+i*30,300,d,9,'#fff',600,'middle') for i,(t,d) in enumerate(zip(['Now','1 PM','2 PM','3 PM','4 PM'],['28°','29°','30°','29°','27°'])))
p1=T(85,46,'Karachi',13,'#fff',500,'middle')+T(85,66,'Partly cloudy',9,'#fff',400,'middle',.75)+C(60,130,28,'#f1d9a0')+C(98,146,24,'#e8eef3',.95)+C(78,150,22,'#e8eef3',.95)+T(85,218,'28°',46,'#fff',300,'middle')+hr+T(85,332,'Humidity · Wind · UV',8,'#fff',400,'middle',.6)
days=['Mon','Tue','Wed','Thu','Fri','Sat']
wk=''.join(T(18,82+i*40,d,10,'#fff',500)+C(70,79+i*40,7,'#f1d9a0' if i%2==0 else '#dfe7ee')+R(92,76+i*40,60,5,'#fff',2.5,.2)+R(96+i*4,76+i*40,34,5,'#f1d9a0',2.5) for i,d in enumerate(days))
p2=T(18,44,'This week',14,'#fff',700)+wk
save('nimbus-weather','Illustrative Nimbus weather app mobile interface','#22364a','#486a89',phone(150,40,'#3d5f7e',p1)+phone(340,74,'#2f4d68',p2))

# 6 Expense
pb='#101a17'; gc='#d4bd88'
don=''.join(C(130,170,24,'none',1,f'stroke="{c}" stroke-width="9" stroke-dasharray="{d} 160" stroke-dashoffset="{-o}" transform="rotate(-90 130 170)"') for c,d,o in [('#1d2b26',0,0)])
segs=''.join(C(38,150,20,'none',1,f'stroke="{c}" stroke-width="9" stroke-dasharray="{d} 126" stroke-dashoffset="{-o}" transform="rotate(-90 38 150)"') for c,d,o in [(gc,50,0),('#7fa393',34,50),('#b88c76',24,84)])
tx=''.join(R(14,226+i*36,142,30,'#17241f',10)+C(30,241+i*36,8,c)+R(46,235+i*36,50,5,'#fff',2.5,.8)+R(46,245+i*36,32,4,'#fff',2,.3)+R(120,238+i*36,28,5,'#fff',2.5,.6) for i,c in enumerate([gc,'#7fa393','#b88c76']))
p1=T(18,44,'Overview',14,'#fff',700)+R(14,56,142,70,gc,14)+T(26,78,'Total balance',8.5,'#2a2616',500)+T(26,104,'Rs 48,250',17,'#1c1a10',700)+R(14,134,142,80,'#17241f',14)+G(46,6,segs)+T(100,148,'Food',8,'#fff',400,'start',.8)+T(100,166,'Travel',8,'#fff',400,'start',.8)+T(100,184,'Bills',8,'#fff',400,'start',.8)+tx
bars=''.join(R(20+i*20,150-h,13,h,gc if i==4 else '#2c4038',4) for i,h in enumerate([40,62,30,76,92,48,58]))
p2=T(18,44,'Spending',14,'#fff',700)+R(14,60,142,110,'#17241f',14)+G(0,76,bars)+''.join(T(26.5+i*20,160,d,7,'#fff',400,'middle',.5) for i,d in enumerate('MTWTFSS'))+tx[:0]+''.join(R(14,184+i*36,142,30,'#17241f',10)+R(24,196+i*36,60,5,'#fff',2.5,.7)+R(120,196+i*36,28,5,gc,2.5) for i in range(4))
save('expense-tracker','Illustrative Expense Tracker mobile interface','#14201c','#2a3d36',phone(150,40,pb,p1)+phone(340,74,pb,p2))

# 7 Cinebox
pb='#150a10'
hero=R(14,58,142,150,'#4a1f30',16)+C(112,100,26,'#e8c9a0',.9)+R(14,128,142,80,'#2a0f1c',16,.85)+R(14,128,142,40,'#2a0f1c',0,.85)+L('M14 190 L60 150 L96 178 L130 140 L156 170 L156 192 Q156 208 140 208 L30 208 Q14 208 14 192Z','#150a10',1,1,'#150a10')+T(24,196,'Now showing',8,'#e8c9a0',500)+R(24,214,0,0,'#000')
p1=T(18,44,'Cinebox',15,'#f4e6d2',700)+hero+T(18,232,'Trending',10,'#f4e6d2',600)+''.join(R(14+i*48,242,44,66,c,8) for i,c in enumerate(['#6b3347','#3b4a5e','#7a5a3a']))+''.join(R(14+i*48,314,36,4,'#f4e6d2',2,.4) for i in range(3))
gr=''.join(R(14+(i%2)*74,64+(i//2)*92,68,84,c,10)+R(14+(i%2)*74,154+(i//2)*92-0,40,4,'#f4e6d2',2,.0) for i,c in enumerate(['#6b3347','#3b4a5e','#7a5a3a','#4d5d4a','#5a3f66','#8a4b3c']))
gr+=''.join(R(14+(i%2)*74,142+(i//2)*92,44,4,'#f4e6d2',2,.45) for i in range(6))
p2=T(18,44,'Browse',14,'#f4e6d2',700)+gr[:0]+''.join(R(14+(i%2)*74,58+(i//2)*96,68,84,c,10)+R(14+(i%2)*74,148+(i//2)*96,44,4,'#f4e6d2',2,.45) for i,c in enumerate(['#6b3347','#3b4a5e','#7a5a3a','#4d5d4a','#5a3f66','#8a4b3c']))
save('cinebox','Illustrative Cinebox mobile interface','#1a1018','#3a1d2b',phone(150,40,pb,p1)+phone(340,74,pb,p2))

# 8 Fuel Guard
dk='#141a1b'; ac='#c9a860'
gauge=L('M60 150 A50 50 0 0 1 160 150','#2a3638',10)+L('M60 150 A50 50 0 0 1 128 106',ac,10)+T(110,146,'Tank level',8,'#fff',400,'middle',.6)
chart=R(190,60,194,110,'#1b2425',10)+L('M200 150 L230 130 L262 138 L296 100 L330 112 L372 84','#7fb0a2',2.5)+L('M200 150 L230 130 L262 138 L296 100 L330 112 L372 84 L372 160 L200 160Z','none',0,.12,'#7fb0a2','')+T(200,76,'Level over time',8,'#fff',400,'start',.6)
dash=R(0,26,400,274,dk)+T(16,50,'Fuel Guard',12,'#fff',700)+R(250,38,134,16,'#1b2425',8)+C(262,46,3.5,'#7fb08a')+T(272,49,'ESP32 node · online',7.5,'#fff',400,'start',.8)+R(16,60,164,110,'#1b2425',10)+G(0,26,gauge)+chart+''.join(R(16+i*130,184,122,90,'#1b2425',10)+T(28+i*130,204,l,8,'#fff',400,'start',.6)+R(28+i*130,214,60,8,'#fff',4,.8)+R(28+i*130,232,90,4,ac if i==1 else '#7fb0a2',2,.7) for i,l in enumerate(['Sensor reading','Alerts','Device status'][:3]) if i<3)
dash=dash.replace('width="122"','width="116"')
pp=T(18,44,'Fuel Guard',14,'#fff',700)+C(85,128,44,'none',1,'stroke="#1f2b2c" stroke-width="11"')+C(85,128,44,'none',1,f'stroke="{ac}" stroke-width="11" stroke-dasharray="170 280" stroke-linecap="round" transform="rotate(-90 85 128)"')+T(85,134,'Level',14,'#fff',600,'middle')+R(14,196,142,46,'#1b2425',12)+C(32,219,8,'#c98a6a')+T(48,216,'Unusual drop',9,'#fff',600)+T(48,230,'Check the vehicle',7.5,'#fff',400,'start',.6)+R(14,252,142,34,'#1b2425',12)+T(28,273,'Sensor connected',8.5,'#fff',400,'start',.8)
save('fuel-guard','Illustrative Fuel Guard IoT dashboard and mobile concept','#101719','#25353a',browser(34,56,400,300,dk,dash,'#2a3436')+phone(452,40,'#101617',pp))

# 9 Nexora
bg='#12141a'; ac='#c9b58b'; pu='#8e93c4'
side=R(0,26,86,314,'#0d0f14')+T(14,50,'Nexora',11,ac,700)+''.join(R(14,70+i*26,58,8,'#fff',4,.8 if i==0 else .22) for i in range(5))
main=T(104,50,'Workspace',12,'#fff',700)+R(104,62,150,86,'#1b1e27',10)+T(116,80,'Document scan',8,'#fff',400,'start',.6)+R(116,90,126,46,'none',6,1,f'stroke="{ac}" stroke-dasharray="4 3" stroke-opacity=".6"')+''.join(R(124,98+i*10,[70,90,50][i],4,'#fff',2,.4) for i in range(3))
main+=R(264,62,150,86,'#1b1e27',10)+T(276,80,'Market signals',8,'#fff',400,'start',.6)+''.join(R(280+i*18,136-h,11,h,pu if i==3 else '#3a3f58',3) for i,h in enumerate([20,34,26,48,36,52]))
main+=R(104,160,310,150,'#1b1e27',10)+T(116,178,'Model output',8,'#fff',400,'start',.6)+L('M116 280 C160 250 190 270 230 228 S320 210 400 190',ac,2.5)+L('M116 292 C170 270 210 286 260 262 S350 240 400 236',pu,2,.8)
chat=R(426,62,84,248,'#1b1e27',10)+T(436,80,'Assistant',8,'#fff',500)+R(434,90,66,34,'#2a2e40',8)+R(442,98,50,4,'#fff',2,.6)+R(442,108,34,4,'#fff',2,.35)+R(434,132,66,26,ac,8,.9)+R(442,142,46,4,'#1b1e27',2,.7)+R(434,166,66,44,'#2a2e40',8)+''.join(R(442,174+i*10,[50,40,46][i],4,'#fff',2,.4) for i in range(3))
save('nexora-ai','Illustrative Nexora AI concept dashboard','#14161d','#2a2d40',browser(55,32,520,340,bg,side+main+chat,'#232733'))
print(os.listdir(O))
