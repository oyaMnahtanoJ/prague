# Prague

Public planning itinerary for two, 18–24 December 2026. The page is in Hebrew, right to left; place, street and venue names stay in Latin script so they match signs and maps.

- [Live itinerary](https://oyamnahtanoj.github.io/prague/)
- [Plain Markdown version](itinerary.md)

The traveller has booked Jungmann Hotel, Jungmannovo náměstí 2, for six nights and confirmed the flight times: 18 December, Smartwings QS1285, TLV 16:50 to PRG 20:00; 24 December, PRG 12:45 to TLV 17:35, all local times. Flight durations are 4 h 10 min outbound and 3 h 50 min return. The return flight number, final fare and baggage allowance are not inferred from the latest ticket details. Airport journeys use Bolt. Elsewhere the route walks short hops, takes one direct tram or metro line when door-to-door time is similar to Bolt, and uses Bolt for the remaining longer trips, always to and from permitted public kerbs. The Municipal House English tour for 22 December remains to be selected. This project has not made any reservations.

## Edit and build

Edit `content.py` for the daily route and bookings, `build.py` for the page structure and planning appendices, and `style.css` for the appearance. Python 3.9 or newer, no dependencies:

```sh
python3 build.py
python3 validate.py
```

Commit the regenerated `index.html` and `itinerary.md` with the sources. GitHub Pages serves the repository root from `main`.

## Verification limits

The page lists stops in order with transfer estimates, not a visit timetable. Flight times remain explicit. Each attraction carries its own opening hours for the visit date, read from the operators on 4–5 December 2026, with closing and last-entry deadlines inline; clock times remain prohibited in route text and introductions. The validator checks that every attraction has hours, sight coverage, transfer fields, requested removals, NIS conversion examples, internal anchors and basic markup. It does not certify future opening hours, tour programmes not yet published, legal road access, queues, ticket availability or actual travel times. Check those against operators before travel. Exchange-rate equivalents are dated estimates, not December guarantees.

Known gaps as of 5 December 2026:

- Prague Castle's Czech page and the cathedral's own site give St Vitus 9:00–17:00, last entry 16:40; the English castle page still says 16:00. The page shows the official times and plans entry by 15:40.
- Municipal House's public tour listing ends at 17 December, so the 22 December slots are unpublished; a midday or afternoon slot follows the Jewish Quarter morning, and an early slot that conflicts with it means the exterior. Old Town Hall's Circuit A supplement is bought on site on Sunday, only if an English slot fits.
- The Wednesday Bolt drop-off near Malostranské náměstí is not confirmed; the page offers a permitted public street by the square or Klárov by Malostranská station.
- Cars may not enter Nádvorní or Trojská near the Troja garden without a district permit, and no general taxi exception is published. Wednesday uses Bolt to and from the Prague Zoo side by Pod Havránkou, which the garden recommends for parking, with a walk to Fata Morgana (estimated, not measured) and back from the Kovárna exit; tram 17 and bus 234, or bus 112 or 234 from Kovárna, are the fallback. At Vyšehrad, Bolt uses the public parking zone in front of Táborská gate; the inner fortress is pedestrian.
- Tuesday's Jewish Quarter, the first block of the morning (Pinkas about 45–60 minutes after opening), is one row and one ticket (Maisel, Pinkas, Old-New, Spanish and the Old Jewish Cemetery), with Kafka's birthplace, Klausen (no exhibition in December), the Ceremonial Hall (under reconstruction until 2027), the Jewish Town Hall and the High Synagogue seen from outside. The Stolpersteine of Blanka Janášová and Max Eckstein and the Jáchymka school are brief outdoor stops on the way. The Bubny station building is under reconstruction and is not visited.
- 23 December (Troja's transit fallback) runs on the PID Christmas school-holiday timetable and 24 December on a Saturday or special one, so no weekday frequency is promised.

Each attraction cites its operator source inline at the stop; some stops cite more than one. Municipal House remains the advance-booked attraction. Day pages carry no dinner suggestions, only the way back to the hotel. Days: Saturday Prague Castle and Lobkowicz Palace; Sunday the Petřín funicular and tower, Charles Bridge eastbound, Old Town Hall and the Old Town Square market; Monday Vyšehrad and Westfield Chodov (dated holiday hours 9:00–21:00); Tuesday the Jewish Quarter first, then Grand Café Orient, Municipal House and one westbound pass of Na Příkopě, the only street-shopping stretch; Wednesday Troja (garden and greenhouse 9:00–16:00, last greenhouse entry 15:30), Bolt to Malá Strana for a flexible late lunch and the Malá Strana visit (St Nicholas inside only if comfortably before its 15:45 last entry), then tram 22 to Národní třída and the Wenceslas Square market last. Malá Strana is a stop only on Wednesday; Sunday only walks through it. Westfield Chodov is the only mall.

The page contains no credentials, booking references or private contact details. The Portugal repository is separate and unchanged.
