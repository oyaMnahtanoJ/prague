# Prague

Public planning itinerary for two, 18–24 December 2026. The page is in Hebrew, right to left; place, street and venue names stay in Latin script so they match signs and maps.

- [Live itinerary](https://oyamnahtanoj.github.io/prague/)
- [Plain Markdown version](itinerary.md)

The traveller has booked Jungmann Hotel, Jungmannovo náměstí 2, for six nights and confirmed the flight times: 18 December, Smartwings QS1285, TLV 16:50 to PRG 20:00; 24 December, PRG 12:45 to TLV 17:35, all local times. Flight durations are 4 h 10 min outbound and 3 h 50 min return. The return flight number, final fare and baggage allowance are not inferred from the latest ticket details. Airport journeys use Bolt. December English tours remain to be selected. This project has not made any reservations.

## Edit and build

Edit `content.py` for the daily route and bookings, `build.py` for the page structure and planning appendices, and `style.css` for the appearance. Python 3.9 or newer, no dependencies:

```sh
python3 build.py
python3 validate.py
```

Commit the regenerated `index.html` and `itinerary.md` with the sources. GitHub Pages serves the repository root from `main`.

## Verification limits

The page lists stops in order with transfer estimates, not a visit timetable. Flight times remain explicit. Each attraction carries its own opening hours for the visit date, read from the operators on 4 December 2026, with closing and last-entry deadlines inline; clock times remain prohibited in route text and introductions. The validator checks that every attraction has hours, sight coverage, transfer fields, requested removals, NIS conversion examples, internal anchors and basic markup. It does not certify future opening hours, tour programmes not yet published, legal road access, queues, ticket availability or actual travel times. Check those against operators before travel. Exchange-rate equivalents are dated estimates, not December guarantees.

Known gaps as of 4 December 2026:

- Prague Castle's Czech page and the cathedral's own site give St Vitus 9:00–17:00, last entry 16:40; the English castle page still says 16:00. The page shows the official times and plans entry by 15:40.
- Old Town Hall's public Circuit A schedule ends at 11 December and Municipal House's public tour listing ends at 17 December, so the tour slots for 20 and 22 December are unpublished. The Tuesday order changes with the booked Municipal House slot; Old Town Hall supplements are bought on site on the day.
- Cars may not enter Nádvorní or Trojská near the Troja garden without a district permit, and no general taxi exception is published. The route reaches Fata Morgana by tram 17 and bus 234 to Botanická zahrada Troja, as the garden recommends, and leaves via Kovárna by bus 112 or 234 and tram 17. The 20 December Old Town Hall Circuit A schedule is not yet published.
- Tuesday's Jewish Quarter is one row and one ticket (Maisel, Pinkas, Old-New, Spanish and the Old Jewish Cemetery), with Kafka's birthplace, Klausen (no exhibition in December), the Ceremonial Hall (under reconstruction until 2027), the Jewish Town Hall and the High Synagogue seen from outside. The Stolpersteine of Blanka Janášová and Max Eckstein and the Jáchymka school are brief outdoor stops on the way. The Bubny station building is under reconstruction and is not visited.
- 23 December runs on the PID Christmas school-holiday timetable and 24 December on a Saturday or special one, so no weekday frequency is promised.

Each attraction cites its operator source inline at the stop; some stops cite more than one. Municipal House remains the advance-booked attraction. Day pages carry no dinner suggestions, only the way back to the hotel. Evenings: Old Town Square market on Saturday, LEVELS on Sunday, Westfield Chodov on Monday (dated holiday hours 9:00–21:00), the only street-shopping stretch on Na Příkopě on Tuesday, and the Wenceslas Square market on Wednesday.

The page contains no credentials, booking references or private contact details. The Portugal repository is separate and unchanged.
