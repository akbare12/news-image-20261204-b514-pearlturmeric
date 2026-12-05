from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
PEARL=(242,220,170); PETROL=(7,74,92); PETROL2=(10,96,116); TURM=(232,164,16)
INK=(24,32,36); MUT=(88,96,96); CARD=(255,253,246); LINE=(196,188,166); RED=(178,38,32); TEAL=(13,122,110)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(sz,b=False): return ImageFont.truetype(FB if b else FR,sz)
img=Image.new("RGB",(W,H),PEARL); d=ImageDraw.Draw(img)
def rr(box,fill,outline=None,r=10,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def wrap(text,font,width):
    words=text.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,lh=None,width=None,maxlines=None):
    lh=lh or int(font.size*1.22)
    lines=wrap(s,font,width) if width else [s]
    if maxlines: lines=lines[:maxlines]
    for ln in lines:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
# masthead petrol block
d.rectangle([0,0,W,106],fill=PETROL)
d.rectangle([0,106,W,114],fill=TURM)
d.rectangle([856,0,W,106],fill=PETROL2)
text(22,10,"THE PEARL LEDGER",f(44,True),(255,252,240))
text(24,62,"FRIDAY  •  4 DECEMBER 2026  •  41 STORIES, TWO SOURCES EACH",f(16,True),TURM)
text(872,14,"NEWS",f(30,True),(255,252,240)); text(872,50,"IMAGE",f(30,True),TURM)
text(668,72,"DATES CHECKED",f(12,True),(210,232,236))
# left map panel
rr([16,528,296,790],(238,190,64),LINE,12,2)
text(28,536,"PIN MAP  1–13",f(17,True),PETROL)
text(196,538,"SCHEMATIC",f(10,True),MUT)
# schematic continents blobs
for box in [(34,578,104,634),(58,640,96,732),(132,574,196,624),(150,630,204,714),(198,568,282,640),(232,654,286,708)]:
    d.rounded_rectangle(box,radius=18,fill=(188,214,206))
pins=[(262,694),(196,582),(218,596),(176,624),(204,642),(168,592),(62,608),(238,664),(88,630),(50,594),(244,626),(270,602),(178,656)]
for i,(x,y) in enumerate(pins,1):
    c=RED if i in (1,2,5) else PETROL
    d.ellipse([x-11,y-11,x+11,y+11],fill=c,outline=(255,255,255),width=2)
    s=str(i); tw=d.textlength(s,font=f(11,True)); d.text((x-tw/2,y-7),s,font=f(11,True),fill=(255,255,255))
text(28,742,"1 Papua · 2 Sarov · 3 Ukraine · 4 Gaza · 5 Hormuz · 6 Moscow/Paris",f(10,True),INK,lh=13,width=256)
text(28,768,"7 USA · 8 India · 9–10 Markets/Tech · 11–13 Asia",f(10,True),INK)
# number strip left
rr([16,126,296,212],(255,253,246),PETROL,12,2)
text(28,134,"NUMBERS OF THE DAY",f(13,True),PETROL)
nums=[("64","Papua+Kendari deaths"),("-6,000","US Nov payroll"),("6.00%","India repo rate"),("~$51,100","Bitcoin Fri snapshot")]
for i,(n,l) in enumerate(nums):
    x=28+(i%2)*138; y=156+(i//2)*30
    text(x,y,n,f(15,True),PETROL); text(x,y+17,l,f(8,True),MUT,width=130,maxlines=1)
# date check
rr([16,222,296,398],PETROL,TURM,12,2)
text(28,230,"DATE CHECK",f(18,True),TURM)
text(28,254,"NOT FRIDAY NEWS — DEC 3 UNLESS NOTED",f(10,True),(255,252,240))
dc=["González back in Venezuela (Dec 3)","Carney: Canada misses 2030 emissions target (Dec 3)","Kyiv mall attack, 4 dead (Dec 3)","WMO strongest El Niño since 1950 warning (Dec 3)","Kim Jong Un ends China visit (Dec 3)","Jensen Huang Senate chip testimony (Dec 3)","UBS billionaires / Europa Clipper flyby (Dec 3)","1-tanker Hormuz claim Dec 3; similar 3-tanker claim Dec 1","Houthi debris injuring 4 in Riyadh (Thu)"]
y=272
for s in dc: y=text(28,y,"• "+s,f(10),(255,252,240),lh=11,width=256,maxlines=2)
# ticker left bottom
rr([16,408,296,518],(255,253,246),LINE,12,2)
text(28,416,"TICKER — FRI SNAPSHOTS",f(13,True),PETROL)
ticks=["Brent ~$93 · Gold ~$3,735/oz","Sensex 83,796.94  +0.52%","Nifty 25,698.90  +50.40","STOXX 600 654.91  -0.25% (08:00 GMT)","Nvidia ~-4% early trade (reported)"]
y=436
for s in ticks:
    d.rectangle([28,y+3,34,y+13],fill=TURM); y=text(42,y,s,f(11,True),INK,lh=14,width=242)
text(28,502,"Snapshot, not close, where stated.",f(9),MUT)
LEADS=[
(1,"INDONESIA · PAPUA","64 DEAD IN PAPUA–KENDARI SERIES","Police said Friday: 62 dead in Papua + 2 in Kendari = 64, 69 injured, 11,111 displaced; Wamena 39 dead. Main riots were Dec 1–2 — not all deaths on Friday.","Reuters · AP","OFFICIAL"),
(2,"RUSSIA · NUCLEAR SITE","5 DEAD AT SAROV; RADIATION NORMAL","Five workers died at the Sarov nuclear-weapons research centre Thu night Dec 3, disclosed Friday. Official cause: gunpowder charge self-detonated in conventional ammo facility; fire out, no public threat.","Reuters · AP","OFFICIAL"),
(3,"UKRAINE · WAR","EXPLOSIVES PLANT HIT OVERNIGHT","Ukraine said it struck the Sverdlov explosives plant in Dzerzhinsk, Nizhny Novgorod region, overnight into Friday; other targets incl. 53rd GRAU Arsenal. Governor: two industrial facilities damaged by Ukrainian drones.","Reuters · Ukraine General Staff","REPORTED"),
]
def card(x,y,w,h,n,kicker,head,body,src,status,big=False):
    rr([x,y,x+w,y+h],PETROL if big else ((255,240,200) if n%2 else CARD),LINE,10,2)
    d.rectangle([x+2,y+2,x+w-2,y+7],fill=TURM if n%2 else PETROL)
    d.ellipse([x+8,y+10,x+34,y+36],fill=RED if status=="CLAIM" else (TURM if big else PETROL))
    s=str(n); tw=d.textlength(s,font=f(13,True)); d.text((x+21-tw/2,y+15),s,font=f(13,True),fill=PETROL if big else (255,255,255))
    text(x+40,y+10,kicker,f(10,True),TURM if big else TEAL,width=w-48,maxlines=1)
    text(x+40,y+24,status,f(9,True),RED if status=="CLAIM" else ((255,252,240) if big else MUT))
    yy=text(x+10,y+38,head,f(16 if big else 14,True),(255,252,240) if big else INK,lh=19 if big else 16,width=w-20,maxlines=3 if big else 1)
    if big:
        yy=text(x+10,yy+1,body,f(11),(255,252,240),lh=14,width=w-20)
        text(x+10,y+h-16,src,f(9,True),TURM,width=w-20,maxlines=1)
    else:
        text(x+10,yy+1,body+" — "+src,f(10),INK,lh=12,width=w-20,maxlines=3)
for i,c in enumerate(LEADS):
    card(308+i*236,126,228,190,*c,big=True)
REST=[
(4,"GAZA · AID","CAMPS CALLED 'DISASTER ZONES'","Committee Fri: displacement sites are “disaster zones”, move to higher ground. 22,500 tents flooded/damaged announced Thu; drowned 5-year-old died Wed.","Anadolu · ANTARA","REPORTED"),
(5,"IRAN · HORMUZ — CLAIM","CLAIM: 3 TANKERS HIT MINES, BURNED","IRGC claims 3 tankers hit mines overnight, burned: 2 north of Khasab, 1 near Musandam. No names/casualties; NOT independently verified.","AP · Arab News","CLAIM"),
(6,"RUSSIA · UK / FRANCE","TRANSCRIPT ROW ESCALATES","UK Amb. Nigel Casey told Russia MFA Fri Burnham–Macron transcript is fake; France summoned senior Russian official. Alleged call Oct 16.","Reuters · AP","CONFIRMED"),
(7,"UNITED STATES · JOBS","PAYROLL -6,000; JOBLESS 4.0%","Nov payroll -6,000 vs forecast +90,000; unemployment 4.1%→4.0% as labour force shrank. Oct revised +144,000.","Reuters · BLS","OFFICIAL"),
(8,"INDIA · RATES","RBI HIKES 50 BP TO 6.00%","Repo 5.50%→6.00% Fri, MPC 5–1. Oct retail inflation 6.09%, above 6% cap; “calibrated tightening”.","RBI · Reuters","OFFICIAL"),
(9,"MARKETS · CRYPTO","BITCOIN TESTS $50,000","Tested $50,000 Fri, ~$51,100 snapshot, lowest since Aug 2024. US spot BTC ETFs -$715.6m Thu. Snapshot, not close.","CoinDesk · Reuters","TODAY"),
(10,"TECH · OPENAI","~$50BN REVENUE, FLAT 2 MONTHS","WSJ: annualised revenue ended Nov ~$50bn, flat ~2 months, nearly 20% below Q4 target. Nvidia ~-4% early.","WSJ · Investopedia","REPORTED"),
(11,"SOUTH KOREA · COURTS","YOON SENTENCE CUT 30 → 23 YEARS","Seoul appeals Fri: Yoon 30→23 yrs in NK-drone / martial-law-pretext case; Kim Yong-hyun 23 yrs, Yeo In-hyung 10.","Reuters · Yonhap","CONFIRMED"),
(12,"NORTH KOREA · SUBMARINE","8,700-TON NUCLEAR SUB NEAR DONE","S. Korean intel disclosed Fri: first nuclear-powered sub exterior, said 8,700t, final stage. Reactor/timing unclear.","Reuters · Yonhap","REPORTED"),
(13,"SAUDI ARABIA · HOUTHI","MISSILE TO RIYADH INTERCEPTED","Saudi defence intercepted Houthi cruise missile toward Riyadh Fri, 2nd night. Debris injuring 4 was Thu.","Al Jazeera · Gulf News/SPA","REPORTED"),
]
for i,c in enumerate(REST):
    col=i%2; row=i//2
    card(308+col*356,322+row*95,348,91,*c)
# ALSO 14-41 bottom band
rr([16,800,1008,1012],PETROL,LINE,10,2)
d.rectangle([16,800,1008,824],fill=TURM)
text(26,803,"ALSO ON FRIDAY 14–41  ·  ONE LINE EACH, SOURCES SHOWN",f(14,True),PETROL)
ALSO=[
"14 OECD raises global growth to 3.2% in 2026, 3.3% in 2027–28 — OECD·Reuters",
"15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters·MLex",
"16 Mercosur leaders meet Montevideo amid Milei–Lula tension, trade debate — Reuters·CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws guilty in HK, life sentences — AP·BBC",
"18 Ethiopia: amended constitution effective Dec 8; amendment Thu — Abay/Fana·EBC",
"19 France/UK Paris talks, ~40 states, Russia 'shadow fleet' — Reuters·Le Monde",
"20 Estonia FM Tsahkna: would close Baltic to Russia if it attacks EU/NATO — RND/Spiegel·DW",
"21 Kyiv mayor declares mourning Fri; city sometimes 700MW of 1,600MW needed — Reuters·SRN",
"22 4 Syrian officers' bodies reach Damascus Fri; died Thu Saudi — SANA·MEE",
"23 Trump: Putin not expected G20 Florida Dec 14–15; Russia sends senior official — AP·NYP",
"24 Bolton sentencing Fri 09:30 EST; seek 5 yrs + $2.25m, outcome unconfirmed — Reuters·AP",
"25 Japan weighs ~¥70tn ($439bn) defence budget vs ¥43tn; not final — Reuters·TradersU",
"26 France backs EU Tesla assisted-driving authorisation; vote Dec 15 — Reuters·CB",
"27 Six EU public banks plan ≥€500m defence funds, maybe 2027 — Reuters·Euronext",
"28 Tesla assisted-driving upgrade to some China models Fri; ready 2–6 wks — Reuters·CNC",
"29 Kioxia files draft US listing, buyback up to 25% for ¥2.2tn Fri — Reuters·Morningstar",
"30 AirAsia Fri: mandatory carbon surcharge RM2–RM15 intl from Jan 15 — Reuters·AFP",
"31 Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty +50.40 at 25,698.90 — HinduBL·TradeBrains",
"32 Europe opens lower Fri: STOXX 600 -0.25% at 654.91, 08:00 GMT, after 6 gains — Reuters·Sharecast",
"33 Brent ~$93, gold ~$3,735/oz Fri snapshot amid US–Iran tension — Moneycontrol·HinduBL",
"34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC·F1i",
"35 Real Madrid Fri extends captain Fede Valverde to 30 June 2031 — Real Madrid·Reuters",
"36 Andhra chase 204/5 beat Punjab 203/8 by 5 wkts, first SMAT final Fri — IANS·UniqueScores",
"37 BCCI: KL Rahul India ODI vice-captain vs Sri Lanka Dec 13–27 — Reuters·ESPNcricinfo",
"38 Captain Amarinder Singh quits BJP, returns to Congress Fri after 5 yrs — HinduBL·Devdiscourse",
"39 Esther Muthoni back in Kenya Fri; Saudi sentence quashed Nov 28 — PeopleDaily·Sing'Oei",
"40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is., depth 10km — USGS·EarthAlerts",
"41 Baroda beat Vidarbha 7 wkts, 167/3 chasing 162; final Andhra Sun — HBets·TechWord",
]
for i,s in enumerate(ALSO):
    col=i//7; row=i%7
    x=26+col*248; y=828+row*26
    text(x,y,s,f(9),(255,252,240),lh=11,width=240,maxlines=2)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png")

