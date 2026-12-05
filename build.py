"""Render the route-only page and matching Markdown document."""
from pathlib import Path
from html import escape as e
from urllib.parse import urlencode
from content import DAYS, HOTEL, BOOKINGS, MARKETS, SOURCES, UPDATED, CHECKED, CZK_NIS

ROOT = Path(__file__).resolve().parent

def price(amount, upper=None):
    rate = CZK_NIS
    original = f'{amount:,}' + (f'–{upper:,}' if upper is not None else '')
    converted = f'{round(amount*rate):,}' + (f'–{round(upper*rate):,}' if upper is not None else '')
    return f'{original} קורונות (כ-{converted} ₪)'

def transfer(r):
    if not r['high']: return r['mode'] + '; ללא מעבר נפרד'
    span = str(r['low']) if r['low'] == r['high'] else f"{r['low']}–{r['high']}"
    return f"{r['mode']} · {span} דק׳"

def link(key, label=None):
    title,url = SOURCES[key]
    return f'<a href="{e(url, quote=True)}">{e(label or title)}</a>'

def maplink(r):
    return 'https://www.google.com/maps/search/?' + urlencode({'api':1,'query':r['target']})

def md_link(key):
    title, url = SOURCES[key]
    return f'[{title}]({url})'

def hours_html(r):
    if not r['hours']: return ''
    source = ''.join(f' {link(k)}' for k in r['src'])
    return f'<p class="hours"><b>שעות:</b> {e(r["hours"])}{source}</p>'

def hours_md(r):
    source = ''.join(f' {md_link(k)}' for k in r['src'])
    return f'  שעות: {r["hours"]}{source}'

def extra_links(r):
    return ''.join(f'{link(k)}' for k in r['links'])

def day_html(day, number):
    rows = []
    for r in day['rows']:
        rows.append(f'''<li><div><span class="place">{e(r['name'])}</span> <span class="type">({e(r['kind'])})</span><br>
        <span class="transfer">{e(transfer(r))}</span>{hours_html(r)}<p class="detail">{e(r['text']).replace(chr(10), '<br>')}</p>
        {f'<p class="note">{e(r["note"])}</p>' if r['note'] else ''}
        <div class="links"><a href="{e(maplink(r), quote=True)}">מיקום במפה</a>{extra_links(r)}</div></div></li>''')
    back = f'<p class="return">{e(day["back"])}</p>' if day['back'] else ''
    badge = f'<div class="daynum" aria-label="יום {number}">{number}</div>' if number is not None else ''
    return f'''<article class="day" id="{day['id']}"><header class="day-head">{badge}
    <div><div class="date">{e(day['label'])}</div><h2>{e(day['title'])}</h2></div></header>
    <p class="intro">{e(day['intro'])}</p><ol class="schedule">{''.join(rows)}</ol><div class="day-bottom">{back}</div></article>'''

TRANSPORT = [
 ('הכלל', 'הולכים ברגל בין תחנות קרובות. כשיש קו ישיר אחד, חשמלית או מטרו, וזמן הדלת-לדלת דומה ל-Bolt, כולל הליכה והמתנה, נוסעים בו: חשמלית 22 ל-Prague Castle ובחזרה מ-Malá Strana, ומטרו C בין Vyšehrad, Westfield Chodov ו-Muzeum. בשאר הנסיעות הארוכות, ובמיוחד כשהתחבורה הציבורית מחייבת החלפה, כמו ל-Troja, נוסעים ב-Bolt. הפוניקולר ל-Petřín הוא חלק מהביקור, בעלייה ובירידה.'),
 ('Bolt: איסוף והורדה רק במקום מותר', 'מזמינים רק מנקודה מותרת ברחוב ציבורי ואליה, וזמני Bolt בדף כוללים איסוף, תנועה והליכה אחרונה. ב-Troja לא נכנסים ברכב לרחובות Nádvorní ו-Trojská ליד הגן; יורדים ועולים בצד של Zoo Praha, ליד החניון ב-Pod Havránkou. ב-Vyšehrad, בחניה הציבורית שלפני Táborská brána; בתוך המבצר הולכים ברגל. גם שטח Prague Castle ומרכז Old Town מוגבלים לרכב, אז יורדים בנקודה המותרת הקרובה. כל זמני הנסיעה ברכב הם הערכות; האפליקציה בזמן אמת קובעת. אין צורך בהשכרת רכב.'),
 ('אילו כרטיסים לקנות', f'בימים עם הרבה הליכה, כרטיסים בודדים. ביום של Petřín, כרטיס ל-24 שעות באפליקציה עולה {price(140)} לאדם וכולל את שתי הנסיעות בפוניקולר. כרטיס ל-72 שעות באפליקציה עולה {price(340)} לאדם; קונים אותו רק אם צפויות מספיק נסיעות.'),
 ('נסיעות לשדה התעופה ב-Bolt', 'מחשבים 40–65 דק׳ מתחילת האיסוף בטרמינל ועד Jungmann Hotel, אחרי איסוף המזוודות, ו-45–65 דק׳ מהגישה לנקודת האיסוף במלון ועד טרמינל היציאה. הזמנים כוללים איסוף והליכה קצרה; הנסיעה עצמה כ-30–45 דק׳. הולכים לנקודת המפגש בשדה שמופיעה באפליקציה ומוודאים גישה מותרת לרכב ליד המלון. בוחרים רכב עם מספיק מקום למזוודות; תנועה, זמני איסוף ומחירים בזמן אמת גוברים על הטווחים האלה. גיבוי: טרוליבוס 59 בין הטרמינל ל-Nádraží Veleslavín, ומטרו A בינה לבין Můstek שליד המלון, בסך הכול כ-40–50 דק׳ בכרטיס ל-90 דקות. כרטיס באפליקציה צריך להפעיל לפחות 60 שניות לפני העלייה לרכב או לפני הכניסה לאזור התשלום במטרו.'),
]
FARES = [('30 דקות',36,72,39),('90 דקות',46,92,50),('24 שעות',140,280,150),('72 שעות',340,680,350)]
CAR = [
 f'נסיעה קצרה במרכז: {price(120, upper=250)} לרכב.',
 f'נסיעה ארוכה בעיר: {price(200, upper=400)} לרכב.',
 f'שדה התעופה, לכל כיוון: {price(450, upper=800)} לרכב.',
 'אלה הערכות תקציב לשניכם יחד, לא הצעות מחיר או תקרות. בדקו את הסכום באפליקציה לפני ההזמנה; בשעות עומס זה יכול לעלות יותר.',
]
ON_DAY = 'את הכרטיסים ל-Prague Castle, ל-Lobkowicz Palace (כרטיס נפרד), ל-St Nicholas Church אם נכנסים, לגן ב-Troja, ל-Petřín Tower ול-Petřín Mirror Maze (כרטיס משולב בקופה הרשמית, 300 קורונות למבוגר; הפוניקולר בנפרד) ול-Jewish Museum (כרטיס אחד לכל אתרי הרובע היהודי, 600 קורונות לאדם) קונים במקום. את הכרטיס ל-Jewish Museum קונים באונליין רק אם הקופה מציגה במפורש תוקף ל-22 בדצמבר. ב-Old Town Hall קונים בקופה ביום ראשון כניסה למגדל ותוספת לסיור English Circuit A, בכפוף למקום; התוספת לא נמכרת באונליין. גם תחבורה ציבורית קונים לפי הצורך; לשני השווקים, ל-Malá Strana ול-Vyšehrad אין כניסה בתשלום. קנייה במקום עלולה לכלול תור, אז בדקו את הגישה באותו יום לפני היציאה.'
FX_NOTE = f'הסכומים בשקלים משוערים, מעוגלים לפי 1 קורונה ≈ {CZK_NIS} ₪, נבדק ב-{UPDATED}. השער בדצמבר ועמלות הכרטיס עשויים להיות שונים.'

def build():
    nav = ''.join(f'<a href="#{d["id"]}">{e(d["label"])}</a>' for d in DAYS)
    overview = ''.join(f'<a href="#{d["id"]}">{e(d["label"].split(" · ")[0])} {d["date"][-2:]}</a><span>{e(d["title"])}</span>' for d in DAYS)
    bookings = ''.join(f'<div class="booking"><span class="when">{e(w)}</span><h3>{e(t)}</h3><p>{e(p)}</p>{link(s) if s else ""}</div>' for w,t,p,s in BOOKINGS)
    markets = ''.join(f'<div class="panel"><h3>{e(n)}</h3><p>{e(why)}</p><p class="small">{e(dates)}<br>{e(day)}</p></div>' for n,why,dates,day in MARKETS)
    fares = ''.join('<tr><td>'+e(label)+'</td>'+''.join(f'<td>{e(price(x))}</td>' for x in values)+'</tr>' for label,*values in FARES)
    transports = ''.join(f'<h3>{e(t)}</h3><p>{e(p)}</p>' for t,p in TRANSPORT)
    car = ''.join(f'<p>{e(p)}</p>' for p in CAR)
    flight_summary = 'טיסות מאושרות, כל השעות מקומיות: 18 בדצמבר, Smartwings QS1285, TLV 16:50 → PRG 20:00; 24 בדצמבר, PRG 12:45 → TLV 17:35. כדי לדעת מה השעה בפראג, מפחיתים שעה אחת מהשעה בישראל. בדקו בכרטיסים את הכבודה ואת תנאי המחיר.'
    intro = f'התחנות מופיעות לפי סדר הביקור, בלי לוח זמנים יומי ובלי משך ביקור. לכל אטרקציה מופיעות שעות הפתיחה שלה באותו תאריך; שעות סגירה וכניסה אחרונה הן מועד אחרון, לא שעת הגעה מומלצת. כל הנסיעות מהמלון יוצאות מ-Jungmann Hotel, Jungmannovo náměstí 2. טווחי הנסיעה כוללים המתנה רגילה היכן שמצוין, והם הערכות ולא מסלולים שנמדדו. ארוחת בוקר רגועה ויציאה בשעות הבוקר המאוחרות; בחרו סיורים מוזמנים שמתאימים לקצב הזה. יום החזרה הוא החריג שמתחיל מוקדם. שעות הפתיחה נבדקו באתרי המפעילים ב-{CHECKED}; בדקו שוב לפני היציאה. שמות המקומות נשארו באותיות לטיניות, כמו בשלטים ובמפות.'
    html = f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="פראג, 18–24 בדצמבר 2026: מסלול לזוג עם זמני נסיעה: Prague Castle ו-Malá Strana, הגן הבוטני ב-Troja, Vyšehrad ו-Westfield Chodov, Old Town ו-Municipal House, Petřín והרובע היהודי, ושני שווקי חג המולד.">
<title>פראג</title><style>{(ROOT/'style.css').read_text()}</style></head><body>
<a href="#itinerary" class="skip">דילוג למסלול</a>
<header class="masthead container"><div class="eyebrow">18–24 בדצמבר 2026</div><h1>פראג</h1>
<div class="actions"><a href="itinerary.md">המסלול כטקסט פשוט</a><a href="https://github.com/oyaMnahtanoJ/prague">GitHub</a><button type="button" onclick="window.print()">הדפסה / שמירה כ-PDF</button></div></header>
<nav class="jump" aria-label="מעבר ליום או לחלק בתכנון"><div class="container">{nav}<a href="#stay">מלון</a><a href="#transport">תחבורה</a><a href="#book">להזמין מראש</a></div></nav>
<main class="container" id="itinerary"><section aria-labelledby="week"><h2 id="week">השבוע במבט אחד</h2><div class="panel overview">{overview}</div><p class="small">{e(intro)}</p><p class="small">{e(flight_summary)}</p></section>
{''.join(day_html(d,i if 0 < i < len(DAYS)-1 else None) for i,d in enumerate(DAYS))}
<section id="stay"><h2>המלון שלכם</h2><div class="panel"><h3>{e(HOTEL[0])}</h3><p>{e(HOTEL[1])}</p><p class="small">{e(HOTEL[2])}</p></div></section>
<section id="markets"><h2>שני שווקי חג המולד</h2><div class="grid">{markets}</div></section>
<section id="transport"><h2>התניידות ועלויות</h2><p class="lede">ברגל בקטעים קצרים, קו ישיר אחד כשהוא מהיר כמו רכב, ו-Bolt לשאר הנסיעות הארוכות.</p><div class="panel">{transports}<p class="small">{link('fares')} · {link('pid')} · {link('airport-pt')} · {link('funicular')}</p></div>
<div class="panel"><h3>מחירי תחבורה ציבורית</h3><div class="table-scroll"><table><thead><tr><th scope="col">תוקף</th><th scope="col">אפליקציה / מבוגר</th><th scope="col">אפליקציה / שני מבוגרים</th><th scope="col">נייר / מבוגר</th></tr></thead><tbody>{fares}</tbody></table></div>
<p class="small">כאן מוצג תוקף הכרטיס, לא משך ביקור מומלץ. הפוניקולר ל-Petřín כלול בכרטיסים ל-24 ול-72 שעות, אבל לא בכרטיסים הרגילים ל-30 או ל-90 דקות. נסיעה בודדת בפוניקולר עולה {e(price(90))} באפליקציה או {e(price(100))} אחרת, לאדם, לכיוון אחד.</p>
<h3>תקציב רכב, לנסיעה</h3>{car}<p class="small">{e(FX_NOTE)} {link('czk-rate')}</p></div></section>
<section id="book"><h2>להזמין מראש, ומתי</h2><p class="lede">הרשימה הקצרה של מה שצריך להזמין מראש. את שאר הכרטיסים קונים במקום.</p><div class="panel">{bookings}</div><div class="panel"><h3>כל השאר: קונים במקום</h3><p>{e(ON_DAY)}</p></div></section>
</main><footer class="footer"><div class="container">פראג · 18–24 בדצמבר 2026</div></footer></body></html>'''
    (ROOT/'index.html').write_text('\n'.join(line.rstrip() for line in html.splitlines())+'\n', encoding='utf-8')
    md=['# פראג','','18–24 בדצמבר 2026','',intro,'',flight_summary,'']
    for i,day in enumerate(DAYS):
        prefix = f'יום {i} · ' if 0 < i < len(DAYS)-1 else ''
        md += [f'## {prefix}{day["label"]}: {day["title"]}','',day['intro'],'']
        for r in day['rows']:
            md.append(f'- **{r["name"]}** ({r["kind"]}); {transfer(r)}.')
            if r['hours']: md.append(hours_md(r))
            md.append('  ' + r['text'].replace(chr(10), chr(10) + '  '))
            if r['note']: md.append('  '+r['note'])
            if r['links']: md.append('  '+' · '.join(md_link(k) for k in r['links']))
        if day['back']: md += ['',day['back']]
        md.append('')
    md += ['## המלון שלכם','',f'### {HOTEL[0]}','',HOTEL[1],'',HOTEL[2],'','## שני שווקי חג המולד','']
    md += [f'- {n}: {why} {dates}; {day}.' for n,why,dates,day in MARKETS]
    md += ['','## התניידות ועלויות','']
    for t,p in TRANSPORT: md += [f'**{t}:** {p}','']
    md += ['| תוקף | אפליקציה / מבוגר | אפליקציה / שניים | נייר / מבוגר |','| --- | --- | --- | --- |']
    md += ['| '+label+' | '+' | '.join(price(v) for v in values)+' |' for label,*values in FARES]
    md += ['',f'פוניקולר, כיוון אחד: {price(90)} באפליקציה או {price(100)} אחרת, לאדם; כלול בכרטיסים ל-24 ול-72 שעות.','']
    md += CAR+['',FX_NOTE,'','## להזמין מראש, ומתי','']
    for w,t,p,s in BOOKINGS:
        md += [f'- **{w}: {t}.** {p}']
        if s: md.append(f'  [{SOURCES[s][0]}]({SOURCES[s][1]})')
    md += ['','### כל השאר: קונים במקום','',ON_DAY,'']
    (ROOT/'itinerary.md').write_text('\n'.join(md),encoding='utf-8')
    print('Built index.html and itinerary.md')

if __name__ == '__main__': build()
