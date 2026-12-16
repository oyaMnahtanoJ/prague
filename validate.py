"""Route coverage and document checks; no visit timetable is maintained."""
from pathlib import Path
from datetime import datetime
from html.parser import HTMLParser
from html import escape
import re
from content import DAYS, REQUIRED, SOURCES, BASE, HOTEL, BOOKINGS, MEAL, HOTEL_KIND, AIRPORT, MARKET

ROOT = Path(__file__).resolve().parent
errors = []
def check(test, message):
    if not test: errors.append(message)
coverage=set()
NO_HOURS = {MEAL, HOTEL_KIND, AIRPORT}
WEEKDAYS = {'Fri':'שישי','Sat':'שבת','Sun':'ראשון','Mon':'שני','Tue':'שלישי','Wed':'רביעי','Thu':'חמישי'}
HEBREW = re.compile('[\u0590-\u05FF]')
def sightseeing_has_clock(day):
    """Allow times in opening hours and in a meal's details."""
    route = {key: value for key, value in day.items() if key != 'rows'}
    route['rows'] = []
    for row in day.get('rows', []):
        skipped = {'hours', 'text'} if row.get('kind') == MEAL else {'hours'}
        route['rows'].append({key: value for key, value in row.items() if key not in skipped})
    return bool(re.search(r'\b\d{1,2}:\d{2}\b', str(route)))

check(not sightseeing_has_clock({'rows': [{'hours': '9:00–16:00'}]}),
      'Opening-hours exception regression')
check(sightseeing_has_clock({'rows': [{'text': 'Start at 11:00'}]}),
      'Route clock-time detection regression')
check(sightseeing_has_clock({'intro': 'Leave at 11:00'}),
      'Intro clock-time detection regression')
for day in DAYS:
    check(day['label'].startswith(WEEKDAYS[datetime.fromisoformat(day['date']).strftime('%a')]+' · '), f'{day["id"]}: weekday mismatch')
    rows=day['rows']
    for r in rows:
        check(bool(r['kind']) and bool(r['mode']), f'Missing type/mode: {r["name"]}')
        check(0 <= r['low'] <= r['high'], f'Invalid transfer: {r["name"]}')
        check(not {'time','visit','slot'} & r.keys(), f'Timetable field remains: {r["name"]}')
        if r['kind'] not in NO_HOURS:
            check(bool(r['hours']), f'Missing opening hours: {r["name"]}')
        check(isinstance(r['src'], tuple) and all(k in SOURCES for k in r['src']), f'Unknown hours source: {r["name"]}')
        check(all(k in SOURCES for k in r['links']), f'Unknown stop link: {r["name"]}')
        check(not re.search('Trojská|Nádvorní', r['target']+' '+r['mode']), f'Car route into restricted Troja streets: {r["name"]}')
        for hour, minute in re.findall(r'\b(\d{1,2}):(\d{2})\b', r['hours']):
            check(int(hour) < 24 and int(minute) < 60, f'Invalid opening time: {r["name"]}')
        check(not HEBREW.search(r['target']), f'Map target must use the Latin place name: {r["name"]}')
        coverage.update(r['cover'])
    if day['id'] not in ('d1','d7'):
        check(not sightseeing_has_clock(day),f'{day["id"]}: sightseeing clock time remains')
    check(not day.get('notes') and not day.get('constraints'), f'{day["id"]}: day-level notes must live on their attraction')
    print(f'{day["label"]}: {len(rows)} ordered stops; transfers and per-attraction hours')

check(REQUIRED <= coverage, 'Missing sights: '+', '.join(sorted(REQUIRED-coverage)))
check(len(DAYS)==7 and DAYS[0]['date']=='2026-12-18' and DAYS[-1]['date']=='2026-12-24','Date range')

class Document(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.anchors=[]; self.tags=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag=='a' and attrs.get('href','').startswith('#'): self.anchors.append(attrs['href'][1:])
        if tag not in ('meta','link','br','hr','img','input','source','wbr','area','base','embed','param','track','col'):
            self.tags.append(tag)
    def handle_endtag(self,tag):
        check(bool(self.tags) and self.tags[-1]==tag,f'Unbalanced HTML closing tag {tag}')
        if self.tags: self.tags.pop()

html=(ROOT/'index.html').read_text()
doc=Document(); doc.feed(html)
check(not doc.tags, 'Unclosed HTML tags')
check(len(doc.ids)==len(set(doc.ids)), 'Duplicate HTML IDs')
check(set(doc.anchors)<=set(doc.ids), 'Broken internal navigation')
for name in ('content.py','index.html','itinerary.md'):
    check('\u2014' not in (ROOT/name).read_text(),f'Em dash in {name}')
check('<h1>פראג</h1>' in html and '<title>פראג</title>' in html,'Incorrect headline')
check('<html lang="he" dir="rtl">' in html, 'Page must be Hebrew, right-to-left')
check(re.findall(r'class="daynum"[^>]*>(\d+)</div>',html)==['1','2','3','4','5'], 'Expected sightseeing days 1–5 only')
arrival=html.split('<article class="day" id="d1">',1)[1].split('</article>',1)[0]
check('class="daynum"' not in arrival and '<h2>הגעה</h2>' in arrival, 'Arrival must be unnumbered')
check('יום 0' not in html and 'יום 0' not in (ROOT/'itinerary.md').read_text(), 'Stale arrival day number')
departure=html.split('<article class="day" id="d7">',1)[1].split('</article>',1)[0]
check('class="daynum"' not in departure and '<h2>חזרה הביתה</h2>' in departure, 'Departure must be unnumbered')
check('יום 7' not in html and 'יום 7' not in (ROOT/'itinerary.md').read_text(), 'Stale departure day number')
for unwanted in ('id="sources"','class="stats"','class="time"','class="duration"','Planning edition','Residence Agnes','Hotel Josef','Hotel Haštal','Charles University','Náměstí Míru','Náměstí Republiky Christmas Market','Kampa','Na Kampě','Crystal Garden','Křišťálová','Palladium','9801','Luxor','Smíchovská','Bell #','ארוחת ערב','נשנוש','class="dinner"',
                 'Saturday routing','Winter closing','Waldstein','Strahov','closed on Mondays','Jewish Museum is closed on Saturdays',
                 'LEVELS','levelsprague','Shakespeare','shakes.cz','Uber'):
    check(unwanted not in html, f'Removed content remains: {unwanted}')
check(sum(r['kind']==MARKET for d in DAYS for r in d['rows'])==2,'Must have two market stops')
check('כשלוש שעות לפני ההמראה' in html,'Missing airport margin guidance')
check('Troja חצי יום' in html,'Missing Troja half-day planning target')
check('hall' in {c for r in DAYS[2]['rows'] for c in r['cover']} and not any('Old Town Hall' in r['name'] for d in DAYS[3:] for r in d['rows']), 'Paid Old Town Hall visit must be on Sunday only')
check('Jungmann Hotel' in BASE and 'Jungmannovo náměstí 2' in BASE, 'Wrong hotel routing base')
check(DAYS[0]['rows'][0]['target']==BASE, 'Arrival map does not point to booked hotel')
check(all('Bolt' in DAYS[i]['rows'][0]['mode'] for i in (0,6)), 'Airport legs must use Bolt')
check('TLV 16:50 → PRG 20:00' in DAYS[0]['intro'], 'Outbound ticket times changed')
check('PRG 12:45 → TLV 17:35' in DAYS[6]['intro'], 'Return ticket times changed')
check(all('שעות מאושרות בכרטיס' in DAYS[i]['intro'] for i in (0,6)), 'Flight confirmation missing')
check(not any(t=='Flights and hotel' for _,t,_,_ in BOOKINGS), 'Booked hotel remains on must-book list')
check(not any('Old Town Hall' in title for _,title,_,_ in BOOKINGS), 'Town Hall must not require advance booking')
check('English Circuit A' in html and 'כרטיסים באונליין כוללים רק את המגדל' in html,
      'Town Hall on-site ticket distinction missing')
check('USD' not in html and 'USD' not in (ROOT/'itinerary.md').read_text(), 'Unused USD display remains')
markdown=(ROOT/'itinerary.md').read_text()
for day in DAYS:
    for r in day['rows']:
        if r['hours']:
            check(escape(r['hours']) in html and r['hours'] in markdown,
                  f'Opening hours missing from generated documents: {r["name"]}')
for name in ('index.html','itinerary.md','README.md'):
    document=(ROOT/name).read_text()
    for stale in ('Haštalsk','Dlouhá třída','hotel area','Supplied fare','choose the hotel','Where to stay','Provisional','provisional'):
        check(stale not in document, f'Stale hotel or flight wording in {name}: {stale}')
check('Charles Bridge' in DAYS[5]['back'] and 'לארוז' in DAYS[5]['intro'], 'Wednesday return from Charles Bridge and packing note missing')
check(all(not any(k=='dinner' for k in d) for d in DAYS), 'Dinner field must stay removed')
check(all(DAYS[i]['back'].startswith('חזרה:') for i in (1,2,5)), 'Return-to-hotel lines missing on Saturday, Sunday or Wednesday')
outside = {r['name'] for d in DAYS for r in d['rows'] if 'מבחוץ' in r['hours']}
for name in ('Archbishop Palace, Schwarzenberg Palace, Šternberk Palace','Powder Tower','National Theatre'):
    check(name in outside, f'Outside-only sight missing: {name}')
def stop(day, name):
    return next(r for r in day['rows'] if r['name']==name)
def order(day):
    return [r['name'] for r in day['rows']]
fata = stop(DAYS[5], 'Fata Morgana, Prague Botanical Garden')
check(order(DAYS[5])==['National Theatre: The Nutcracker','Fata Morgana, Prague Botanical Garden','הגנים הפתוחים ב-Troja','שוק חג המולד ב-Wenceslas Square','מסעדת הפתעה ליד Charles Bridge'], 'Wednesday must run the ballet, Troja, the Wenceslas Square market and the surprise restaurant')
check('מיד אחרי המופע' in fata['text'] and '23 בדצמבר' in fata['note'] and 'pid-calendar' in fata['links'], 'Wednesday Troja timing or 23 December fallback timetable missing')
check('23 בדצמבר' in stop(DAYS[5], 'הגנים הפתוחים ב-Troja')['hours'] and '16:03' in stop(DAYS[5], 'הגנים הפתוחים ב-Troja')['hours'], 'Troja Wednesday hours or sunset missing')
check(not any('רשות' in r['name'] or 'רשות' in r['kind'] for d in DAYS for r in d['rows'] if r['kind']==MARKET or 'Troja' in r['name'] or 'Fata' in r['name']), 'Troja and markets must not be optional')
check('Bolt' in fata['mode'] and 'Pod Havránkou' in fata['mode'] and 'troja-zoo' in fata['links'], 'Fata Morgana must be reached by Bolt to the Zoo side by Pod Havránkou')
check('234' in fata['note'] and 'Botanická zahrada Troja' in fata['note'] and 'bus234' in fata['links'], 'Troja transit fallback missing')
garden = stop(DAYS[5], 'הגנים הפתוחים ב-Troja')
check('רשות' not in garden['name'] and 'רק אם יש זמן' not in garden['text'], 'Troja outdoor gardens must be a regular stop')
back_troja = stop(DAYS[5], 'שוק חג המולד ב-Wenceslas Square')
check('Kovárna' in back_troja['mode'] and 'Bolt' in back_troja['mode'] and 'Pod Havránkou' in back_troja['text'] and '112' in back_troja['note'], 'Troja return must leave via Kovárna to a Zoo-side Bolt pickup, with the bus fallback')
check(order(DAYS[2])[-4:]==['Old Town Hall','Astronomical Clock','Old Town Square ו-Týn','שוק חג המולד ב-Old Town Square'], 'Sunday must run Old Town Hall, the Clock, Týn, then the Old Town Square market last')
check(not any(r['kind']==MARKET for r in DAYS[1]['rows']), 'Saturday market must move to Sunday')
check('15:30' in fata['hours'], 'Fata Morgana last entry missing')
vitus = stop(DAYS[1], 'St Vitus Cathedral')
check(all(t in vitus['hours'] for t in ('17:00','16:40','15:40')), 'Cathedral official hours and cautious cutoff missing')
check({'castle-cs','cathedral'} <= set(vitus['src']), 'Cathedral hours must cite the Czech castle page and the cathedral site')
check(order(DAYS[3])==['Vyšehrad','Westfield Chodov'], 'Monday must be Vyšehrad, then Westfield Chodov for the rest of the day')
check('Táborská brána' in stop(DAYS[3], 'Vyšehrad')['mode'] and 'vysehrad' in stop(DAYS[3], 'Vyšehrad')['src'], 'Vyšehrad Bolt drop-off at Táborská gate missing')
check('מטרו C ישיר' in stop(DAYS[3], 'Westfield Chodov')['mode'] and 'מטרו C ישיר' in DAYS[3]['back'] and 'Muzeum' in DAYS[3]['back'], 'Monday direct metro C legs missing')
check('9:00–21:00' in stop(DAYS[3], 'Westfield Chodov')['hours'] and 'westfield' in stop(DAYS[3], 'Westfield Chodov')['src'], 'Westfield dated holiday hours missing')
tue = order(DAYS[4])
check(tue==['הרובע היהודי: Jewish Town of Prague','Grand Café Orient','Powder Tower','Obecní dům, Municipal House','Na Příkopě','Pařížská'], 'Tuesday must be the Jewish Quarter first, then Orient, Powder Tower, Municipal House, Na Příkopě and Pařížská last')
parizska = stop(DAYS[4], 'Pařížská')
check(parizska['target']=='Pařížská 1, Prague' and 'Můstek' in parizska['mode'] and 'Old Town Square' in parizska['mode'] and {'parizska','lv'} <= set(parizska['src']) and '10:00–19:00' in parizska['hours'], 'Pařížská stop, route via Můstek or sources missing')
check(not any(r['name']=='Můstek' for d in DAYS for r in d['rows']), 'Můstek is a route note, not a stop')
check('Pařížská' in DAYS[4]['back'] and '8–12' in DAYS[4]['back'], 'Tuesday return from Pařížská missing')
sat = order(DAYS[1])
check(sat[-2:]==['Lobkowicz Palace','Malá Strana: Malostranské náměstí והסמטאות'], 'Saturday must end with Lobkowicz, then the Malá Strana attraction')
lesser = stop(DAYS[1], 'Malá Strana: Malostranské náměstí והסמטאות')
check({'lesser-town','nicholas'} <= set(lesser['cover']) and '15:45' in lesser['hours'] and 'St Nicholas' in lesser['note'] and 'Nerudova' in lesser['text'], 'Saturday Malá Strana stop, St Nicholas condition or walk missing')
shopping = [(d['id'], r['name']) for d in DAYS for r in d['rows'] if r['kind']=='רחוב קניות']
check(shopping==[('d5','Na Příkopě'),('d5','Pařížská')], 'Na Příkopě and Pařížská on Tuesday must be the only street-shopping stops')
quarter = stop(DAYS[4], 'הרובע היהודי: Jewish Town of Prague')
check(not any('Synagogue' in r['name'] or 'Cemetery' in r['name'] for d in DAYS for r in d['rows']), 'Jewish Quarter sites must stay in one row')
for site in ('Kafka’s birthplace','High Synagogue','Jewish Town Hall','Klausen Synagogue','Maisel Synagogue','Pinkas Synagogue','Spanish Synagogue','Old Jewish Cemetery','Old-New Synagogue','Ceremonial Hall'):
    check(site in quarter['text'], f'Jewish Quarter row missing {site}')
for site in ('Maisel Synagogue','Pinkas Synagogue','Old-New Synagogue','Spanish Synagogue'):
    check(re.search(re.escape(site)+r'[^.]{0,4}בפנים', quarter['text']), f'Ticketed interior not marked inside: {site}')
check('Old Jewish Cemetery, כניסה עם הכרטיס' in quarter['text'], 'Cemetery must be marked as the ticketed outdoor site')
check('אי אפשר להיכנס שוב' in garden['note'], 'Troja re-entry rule missing')
for site in ('Kafka’s birthplace','Klausen Synagogue','Ceremonial Hall','Jewish Town Hall','High Synagogue'):
    seg = quarter['text'][quarter['text'].index(site)-80:quarter['text'].index(site)+120]
    check('מבחוץ' in seg, f'Non-ticketed site not marked outside: {site}')
text = quarter['text']
check(all(f'{n}. {site}' in text for n, site in ((1,'Pinkas Synagogue'),(2,'Old Jewish Cemetery'),(4,'Old-New Synagogue'),(5,'Maisel Synagogue'),(7,'Spanish Synagogue'),(8,'Kafka’s birthplace'))), 'Jewish Quarter walking order from the bridge changed')
check('Terezín' in text and 'Pinkas ובית הקברות קודמים' in quarter['note'], 'Pinkas memorial and cemetery priority missing')
check('600 קורונות (כ-85 ₪)' in text and 'שלושה ימי פתיחה' in text and '2–3 שעות' in text, 'Jewish Quarter ticket facts missing')
check({'janasova','jachymka','academy','kafka','jewish-admission'} <= set(quarter['links']) and {'jewish-hours','jewish-rules'} <= set(quarter['src']), 'Jewish Quarter sources missing')
check('16:00' in quarter['hours'] and '17:00' in quarter['hours'], 'Jewish Quarter last admission or Old-New hours missing')
check('9:00–21:00' in stop(DAYS[4], 'Grand Café Orient')['hours'], 'Grand Café Orient operator hours missing')
check('מערבה' in stop(DAYS[4], 'Na Příkopě')['text'] and 'ובחזרה' not in stop(DAYS[4], 'Na Příkopě')['text']+stop(DAYS[4], 'Na Příkopě')['note'], 'Na Příkopě must be one westbound pass')
municipal = stop(DAYS[4], 'Obecní dům, Municipal House')
check('מבחוץ' in municipal['kind'] and 'מבחוץ' in municipal['hours'] and not any('Municipal House' in title for _,title,_,_ in BOOKINGS), 'Municipal House must be exterior only and absent from advance bookings')
check(not any('(רשות)' in r['name'] for d in DAYS[3:5] for r in d['rows']), 'Monday and Tuesday stops must be regular')
check('22' in stop(DAYS[1], 'Hradčanské náměstí')['mode'] and '22' in DAYS[1]['back'], 'Saturday direct tram 22 legs missing')
check(order(DAYS[2])[:7]==['National Theatre','Petřín Gardens: Rose Garden והרמה העליונה','Petřín Tower','Petřín Mirror Maze','Charles Bridge','ארוחת צהריים בצד של Old Town','Old Town Hall'], 'Sunday must run National Theatre, Petřín Gardens, Tower, Mirror Maze, Charles Bridge, lunch, then Old Town Hall')
maze = stop(DAYS[2], 'Petřín Mirror Maze')
check('10:00–18:00' in maze['hours'] and 'maze' in maze['src'] and '150' in maze['note'] and '300' in stop(DAYS[2], 'Petřín Tower')['note'] and 'petrin-gardens' in stop(DAYS[2], 'Petřín Gardens: Rose Garden והרמה העליונה')['src'], 'Petřín Gardens or Mirror Maze hours, prices or sources missing')
for d in DAYS[2:]:
    check(not any(c in ('lesser-town','nicholas') for r in d['rows'] for c in r['cover']) and not any('Malá Strana' in r['name'] or 'St Nicholas' in r['name'] for r in d['rows']), f'{d["id"]}: Malá Strana is a stop only on Saturday')
check('פוניקולר' in stop(DAYS[2], 'Petřín Gardens: Rose Garden והרמה העליונה')['mode'] and 'Pohořelec' in stop(DAYS[2], 'Petřín Gardens: Rose Garden והרמה העליונה')['note'] and 'יורדים בפוניקולר' in stop(DAYS[2], 'Charles Bridge')['text'] and 'מזרחה' in stop(DAYS[2], 'Charles Bridge')['text'], 'Sunday funicular round trip, fallback or eastbound bridge missing')
check('Jungmann Hotel' in quarter['mode'] and '45–60 דק׳ אחרי הפתיחה' in quarter['text'], 'Tuesday Jewish Quarter morning arrival target missing')
check('22 בדצמבר' in quarter['hours'] and '22 בדצמבר' in quarter['note'] and '24 בדצמבר' in quarter['hours'], 'Jewish Quarter 22 December hours or ticket date missing')
check('20 בדצמבר' in stop(DAYS[2], 'Old Town Hall')['hours'] and 'רק אם' in stop(DAYS[2], 'Old Town Hall')['text'], 'Sunday Old Town Hall date or conditional Circuit A missing')
check('ביום ראשון' in html.split('id="book"')[1] and 'תוקף ל-22 בדצמבר' in html.split('id="book"')[1], 'Ticket section dates must follow the new days')
check('60 שניות' in html, 'PID ticket activation lead time missing')
check('כדי לדעת מה השעה בפראג, מפחיתים שעה אחת מהשעה בישראל' in html, 'Time-zone sentence missing')
check('PRG' in DAYS[6]['intro'] and 'QS' not in DAYS[6]['intro'], 'Return flight number must not be inferred')
from build import price
check(price(100)=='100 קורונות (כ-14 ₪)','CZK conversion regression')
check(price(450,upper=800)=='450–800 קורונות (כ-64–113 ₪)','Range conversion regression')
if errors:
    print('\n'.join('ERROR: '+x for x in errors)); raise SystemExit(1)
print('PASS: route coverage, requested removals, transfers, conversions and HTML structure. Live access and routes require manual checks; no timetable is claimed.')
