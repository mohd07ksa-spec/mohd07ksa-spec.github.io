# رسومات SVG بألوان الهوية. كلها viewBox عرضها 340 عشان تنقرأ على الجوال.
import json
Y,B,G,R,T,M,L,C='#FFCC4D','#8FA8C2','#4FD18B','#FF6B6B','#F5F3EE','#9AAABB','#2E4157','#233447'
def svg(h,b,label): return f'<svg viewBox="0 0 340 {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def tx(x,y,s,c=T,z=13,w=700,a='middle'): return f'<text x="{x}" y="{y}" fill="{c}" font-size="{z}" font-weight="{w}" text-anchor="{a}" direction="rtl">{s}</text>'
def box(x,y,w,h,f,st='none',r=12): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="1.5"/>'
F={}
# money: 4 sources into the company
b=box(110,92,120,56,Y)+tx(170,117,'الشركة','#1C2A39',16,900)+tx(170,137,'العقارية','#1C2A39',13,700)
for x,y,t,s,c in [(8,8,'السعي','2.5% من البيع',B),(190,8,'التطوير','تبني وتبيع',B),(8,178,'إدارة الأملاك','رسوم كل شهر',B),(190,178,'تسويق مشاريع','نسبة من المطوّر',B)]:
    b+=box(x,y,142,52,C,c)+tx(x+71,y+23,t,T,15,900)+tx(x+71,y+42,s,M,12,400)
    cx=x+71; y1=60 if y<50 else 178; y2=92 if y<50 else 148
    ex=140 if x<100 else 200
    d=5 if y<50 else -5
    b+=f'<path d="M{cx},{y1} L{ex},{y2-d}" stroke="{Y}" stroke-width="2.5" fill="none"/><circle cx="{ex}" cy="{y2-d}" r="4" fill="{Y}"/>'
F['money']=svg(238,b,'مصادر دخل الشركة العقارية')
# journey
st=[('يفكر','تعليم'),('يقارن','أرقام ومقارنات'),('يتواصل','رد سريع'),('يزور','صدق'),('يوقّع','طمأنينة')]
b=f'<path d="M300,30 V258" stroke="{L}" stroke-width="4"/>'
for i,(a,c) in enumerate(st):
    y=30+i*57
    hot=i==4
    b+=f'<circle cx="300" cy="{y}" r="16" fill="{Y if hot else C}" stroke="{Y}" stroke-width="2"/>'+tx(300,y+5,str(i+1),'#1C2A39' if hot else Y,14,900)
    b+=box(12,y-21,262,42,C)+tx(262,y+6,a,T,16,900,'start')+tx(24,y+5,'يحتاج: '+c,M,13,400,'end')
F['journey']=svg(290,b,'رحلة المشتري في خمس مراحل')
# retention
P={'r1':('M34,24 C44,30 50,112 64,122 S210,136 322,146',R,(34,34)),'r2':('M34,24 C90,44 160,72 322,104',G,None),'r3':('M34,24 C80,38 130,50 168,56 L184,118 C224,128 284,134 322,140','#FFB020',(158,36)),'r4':('M34,24 C84,48 142,76 190,86 C204,74 216,70 228,84 C262,100 300,106 322,110',Y,(186,48))}
def curve(d,c,z,ox=0,oy=0,sc=1):
    g=f'<g transform="translate({ox},{oy}) scale({sc})">'
    if z: g+=f'<rect x="{z[0]}" y="18" width="{z[1]}" height="142" fill="{c}" opacity=".18"/>'
    g+=f'<path d="M34,18 V160 H326" stroke="{M}" stroke-width="1.5" fill="none"/><path d="{d}" stroke="{c}" stroke-width="{4/sc if sc<1 else 4}" fill="none" stroke-linecap="round"/></g>'
    return g
for k,(d,c,z) in P.items():
    F[k]=svg(186,curve(d,c,z)+tx(50,178,'البداية',M,12,400)+tx(300,178,'النهاية',M,12,400)+tx(17,12,'100%',M,11,400)+tx(20,160,'0',M,11,400),'منحنى استمرار')
b=''
for (k,t,s),(x,y) in zip([('r1','الافتتاحية ضعيفة','غيّر أول لقطة'),('r2','فيديو صحي','كرر الأسلوب'),('r3','ملل في النص','احذف الجزء'),('r4','جزء أعادوه','سوّ عنه فيديو')],[(174,4),(4,4),(174,132),(4,132)]):
    d,c,z=P[k]; b+=box(x,y,162,120,C)+curve(d,c,z,x+4,y+2,.45)+tx(x+81,y+94,t,c,14,900)+tx(x+81,y+111,s,M,12,400)
F['ret']=svg(256,b,'أشكال منحنى الاستمرار الأربعة')
# scalpel: time runs right to left like Arabic reading
b='';x=336
for w,t,c,f in [(46,'0–3',Y,'#1C2A39'),(74,'3–10',B,'#0E1620'),(150,'النص',C,T),(56,'الخاتمة',G,'#0E1620')]:
    x-=w; b+=f'<rect x="{x}" y="6" width="{w-3}" height="40" rx="8" fill="{c}"/>'+tx(x+(w-3)/2,31,t,f,13,900).replace('direction="rtl"','direction="ltr"')
for i,(c,t,s) in enumerate([(Y,'الافتتاحية','ليش ما مرّيت؟'),(B,'الوعد','ليش كمّلت؟'),(M,'النص','هل ملّيت؟'),(G,'الخاتمة','وش طلب مني؟')]):
    y=62+i*42; b+=box(4,y,332,36,C)+f'<rect x="322" y="{y+8}" width="6" height="20" rx="3" fill="{c}"/>'+tx(312,y+24,t,T,15,900,'start')+tx(16,y+24,s,M,14,400,'end')
F['scalpel']=svg(234,b,'تقسيم الفيديو إلى أربع قطع')
# batches
b=''
for i,(r,t) in enumerate([(22,'دفعة صغيرة'),(38,'دفعة أكبر'),(56,'انتشار')]):
    cx=[296,206,82][i]; b+=f'<circle cx="{cx}" cy="76" r="{r}" fill="{[C,B,Y][i]}" stroke="{Y}" stroke-width="2"/>'+tx(cx,156,t,T,14,900)
for a,c in ((270,250),(164,144)): b+=f'<path d="M{a},76 H{c} m7,-6 l-7,6 l7,6" stroke="{T}" stroke-width="2.5" fill="none"/>'
b+=tx(260,58,'نجح؟',G,12,700)+tx(155,58,'نجح؟',G,12,700)+tx(170,182,'إذا مرّوا عليه بسرعة، يوقف التوزيع',R,13,700)
F['batches']=svg(192,b,'توزيع الفيديو على دفعات')
# hooks
b=''
for i,(t,e) in enumerate([('السؤال','ليش ما انباعت 6 شهور؟'),('التحذير','لا توقّع قبل ما تشوف هذا'),('الرقم','أرخص من اللي جنبه وأكبر'),('القصة','عاشوا هنا 15 سنة، وأمس..'),('المقارنة','نفس السعر، ووحدة غلطة'),('الفضول البصري','باب خزانة يفتح على غرفة')]):
    y=4+i*44; b+=box(4,y,332,38,C)+f'<circle cx="314" cy="{y+19}" r="12" fill="{Y}"/>'+tx(314,y+24,str(i+1),'#1C2A39',13,900)+tx(294,y+25,t,T,15,900,'start')+tx(14,y+24,e,M,12.5,400,'end')
F['hooks']=svg(268,b,'أنواع الافتتاحية الستة')
# earn: how the marketer earns
b=box(70,4,200,44,C,B)+tx(170,24,'شقة بـ 800,000 ريال',T,15,900)+tx(170,41,'سعر البيع',M,12,400)
b+=f'<path d="M170,48 V66 m-6,-7 l6,7 l6,-7" stroke="{Y}" stroke-width="2.5" fill="none"/>'
b+=box(70,70,200,48,Y)+tx(170,90,'السعي 2.5%','#1C2A39',15,900)+tx(170,107,'20,000 ريال','#1C2A39',14,900)
b+=f'<path d="M130,118 L90,138 M210,118 L250,138" stroke="{Y}" stroke-width="2.5" fill="none"/>'
b+=box(176,140,160,48,C,G)+tx(256,161,'تمت الصفقة',G,15,900)+tx(256,179,'ياخذ سعيه أو نصيبه منه',M,12,400)
b+=box(4,140,160,48,C,R)+tx(84,161,'ما تمت',R,15,900)+tx(84,179,'تعب شهرين وصفر ريال',M,12,400)
F['earn']=svg(194,b,'كيف يكسب المسوق من السعي')
# types of marketers
b=''
for i,(t,s,c) in enumerate([('النشيط الفرد','ينشر ويدفع لحاله: ابدأ فيه',Y),('الجديد','متحمس وميزانيته صغيرة',B),('الموظف في شركة','يحتاج موافقة مديره',B),('مسوق المشاريع','يشرح شي ما انبنى',B)]):
    y=4+i*50; h=i==0
    b+=box(4,y,332,44,Y if h else C,'none' if h else L)+tx(322,y+28,t,'#1C2A39' if h else T,16,900,'start')+tx(16,y+27,s,'#1C2A39' if h else M,13,700 if h else 400,'end')
F['types']=svg(206,b,'أنواع المسوقين الأربعة')
# funnel
b=''
for i,(t,s,w,c,k) in enumerate([('فيديو','يحل مشكلة صغيرة',332,B,'#0E1620'),('الملف المجاني','يكتب: دليل',272,C,T),('3 رسائل مفيدة','درس، مثال، سؤال',212,C,T),('الحقيبة','99 ريال',152,Y,'#1C2A39')]):
    y=4+i*58; x=170-w/2
    b+=box(x,y,w,46,c,'none' if c!=C else Y)+tx(170,y+21,t,k,15,900)+tx(170,y+38,s,k if c!=C else M,12,700 if c!=C else 400)
    if i<3: b+=f'<path d="M170,{y+47} v9 m-5,-5 l5,5 l5,-5" stroke="{Y}" stroke-width="2.5" fill="none"/>'
F['funnel']=svg(228,b,'الطريق من الفيديو إلى الشراء')
# diagnosis of a weak video
b=''
for i,(q,n,a) in enumerate([('وقفوا؟','لا','غيّر أول 3 ثواني'),('كمّلوا؟','لا','احذف الجزء الممل'),('سووا شي؟','لا','وضّح الطلب الأخير'),('هم مسوقين؟','لا','كلّمه من أول كلمة')]):
    y=4+i*56
    b+=box(206,y,130,38,Y)+tx(271,y+25,q,'#1C2A39',15,900)+f'<path d="M204,{y+19} H176 m7,-6 l-7,6 l7,6" stroke="{R}" stroke-width="2.5" fill="none"/>'+tx(190,y+10,n,R,12,900)+box(4,y,168,38,C,R)+tx(88,y+24,a,T,13,700)
    b+=f'<path d="M271,{y+39} v14 m-5,-5 l5,5 l5,-5" stroke="{G}" stroke-width="2.5" fill="none"/>'+tx(252,y+51,'إيه',G,12,900)
b+=box(206,228,130,38,G)+tx(271,252,'كرره','#0E1620',15,900)
F['diag']=svg(270,b,'تشخيص الفيديو الضعيف بأربع أسئلة')
# geo signals: strength ranking, conceptual
b=tx(332,16,'وش يأثر أكثر؟',T,14,900,'start')
for i,(t,w,c) in enumerate([('يوقفون ويكمّلون',320,Y),('مثال ولهجة من المدينة',236,B),('اسم المدينة والبحث',192,B),('وسم الموقع',128,L),('بلد الحساب',96,L)]):
    y=26+i*40; b+=f'<rect x="{336-w}" y="{y}" width="{w}" height="32" rx="9" fill="{c}"/>'+tx(326,y+21,t,'#0E1620' if c!=L else T,13,900,'start')
b+=tx(170,242,'ترتيب تقريبي، مو أرقام رسمية',M,12,400)
F['geo']=svg(250,b,'العوامل التي تؤثر في وصول الفيديو لمدينة')
json.dump(F,open('figs.json','w'),ensure_ascii=False)
print(list(F))
