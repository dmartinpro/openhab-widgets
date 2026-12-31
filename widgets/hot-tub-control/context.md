# Widget context: hot_tub_control

## Purpose

Control panel for a hot tub exposed through ESP-IQ2020 and the openHAB ESPHome
binding: temperature, lights, jets, mode toggles, power and energy, plus a read-only
status of the spa trapdoor. Meant for a
popup (about 630px) or a phone.

## Items / Groups used

Each is an item prop. Default name is `Spa_` + suffix.

- `Current_Temperature`, `Heater_Outlet` (Number:Temperature) - read-only
- `Temperature_Target_temperature` (Number:Temperature) - setpoint, 26.5 to 40 °C, step 0.5.
  `Target_Temperature` is a read-only duplicate and is not used.
- `Lights` (Switch)
- `Color_Underwater` (String) - Blue, Cyan, Green, White, Yellow, Red, Violet.
  The tub shows each one shifted by one, see Layout notes.
- `Intensity_Underwater` (Number) - 0 to 3
- `Color_Cycle_Speed` (String) - Off, Slow, Normal, Fast
- `Jets_1_State` (Switch) - one-speed pump. `Jets_1_Speed` is not used.
- `Jets_2_State` (Switch), `Jets_2_Speed` (Dimmer) - raw level 1 or 2
- `Clean_Cycle`, `Summer_Timer` (Switch)
- `Heater_Power`, `Pumps_Power`, `Circulation_Pump_Power` (Number:Power)
- `Heater_Energy`, `Pump_Energy`, `Circulation_Pump_Energy` (Number:Energy)

Trapdoor, all Contact and read-only (`OPEN` = signal 1, `CLOSED` = signal 0):

- `Trapdoor_Spa_Bas` (`spaLowItem`) - spa down
- `Trapdoor_Fdc_Ouverture`, `Trapdoor_Fdc_Fermeture` (`openStopItem`,
  `closedStopItem`) - open and closed end stops, shown as "Trapdoor open" and
  "Trapdoor closed"
- `Trapdoor_Montee`, `Trapdoor_Descente` (`upItem`, `downItem`) - up, down
- `Trapdoor_Etat_Pause` (`pauseItem`) - pause
- `Trapdoor_Etat_Erreur` (`errorItem`) - error

## Config parameters

- `maxWidth` (TEXT, default `40rem`) - maximum widget width.
- One item prop per item above (`currentTempItem`, `jets2SpeedItem`, ...).

### Labels

Every word has an optional text prop, in the **Labels (optional)** group.
`colorLabel`, `intensityLabel`, `cycleLabel`, `lightLabel` and the trapdoor
labels only appear as hover titles. An empty prop shows the English default.
Only the display changes: commands and state checks stay the same.

| Prop | English default |
|---|---|
| `lightLabel` | Light |
| `colorLabel` | Color |
| `intensityLabel` | Intensity |
| `cycleLabel` | Cycle |
| `offLabel` | Off |
| `onLabel` | On |
| `slowLabel` | Slow |
| `normalLabel` | Normal |
| `fastLabel` | Fast |
| `jets1Label` | Jets 1 |
| `jets2Label` | Jets 2 |
| `cleanCycleLabel` | Clean cycle |
| `summerTimerLabel` | Summer timer |
| `heatingLabel` | Heating |
| `heaterIdleLabel` | Heater idle |
| `outletLabel` | Outlet |
| `heaterLabel` | Heater |
| `pumpsLabel` | Pumps |
| `circulationLabel` | Circulation |
| `totalLabel` | Total |
| `spaDownLabel` | Spa down |
| `trapdoorOpenLabel` | Trapdoor open |
| `trapdoorClosedLabel` | Trapdoor closed |
| `upLabel` | Up |
| `downLabel` | Down |
| `pauseLabel` | Pause |
| `errorLabel` | Error |
| `noErrorLabel` | No error |

## Layout notes

- Three cards. Row 1: gauge and heating line, then the trapdoor pictograms in one
  column on the right (no wrapping, so it stays there on a phone). Row 2: the
  control rows, centered. Row 3: power summary, detail on its own line below.
- Static HTML render with mock items: at 630px about 390px high (450px with the
  power detail open). No horizontal overflow at 630px or 375px. Not measured in
  Main UI.
- Temperature gauge: an SVG arc of 240 degrees covering 26 to 40 °C. The filled
  part follows the current temperature: blue below 34 °C, green from 34, red
  from 39. The red mark shows the setpoint; a white halo keeps it visible on
  the red arc. Values
  outside the range are clamped, a non-numeric state counts as 26. The SVG and
  the text (current temperature, then - setpoint +) share one grid cell.
- The controls share one chip template, fed by rows of groups in the repeater
  `in` expression. Each chip carries its command (`c`) and lit state (`on`).
  Jets use one water-jet icon (`jet:true`).
- Color cycle is one button: it shows the current speed and sends the next one
  (Off, Slow, Normal, Fast, Off). An unknown state shows `?` and sends `Off`.
- Intensity `−` / `+` are clamped to 0..3. An unknown state shows `?/3` and
  counts as 0.
- Colours are dots without names. The tub's colours are shifted by one,
  so each dot sends another option name, and is selected when the state
  equals that name:

  | Dot | Violet | Blue | Cyan | Green | White | Yellow | Red |
  |---|---|---|---|---|---|---|---|
  | Sends | Blue | Cyan | Green | White | Yellow | Red | Violet |

  Revert this if the ESPHome select options are ever reordered.
- Power summary: total W and kWh. A non-numeric item shows `-`, and so does the
  total. Tapping it sets `vars.powerDetail` to `open` or `closed` (default
  closed), which shows the W and kWh per consumer.
- Jets 2 level 1 or 2 sends two commands. The inner `oh-link` sends the speed,
  then the outer one sends `ON` to the state item.
  - A speed command alone turns the pump off: `control()` in the ESP-IQ2020 fan
    component treats a missing state as off.
  - `ON` alone does not choose the level: it gives the top speed or 1,
    depending on the speed ESPHome has stored.
  - The ESPHome binding (`FanMessageHandler`) merges commands for one fan sent
    within about 400 ms into one request.
- Jets 1 `ON` alone is enough.
- A chip is lit from State and Speed together. State `OFF` wins.
- "Heating" shows when heater power is above 50 (assumes the item is in W).
- Trapdoor pictograms: inline SVG, one per topic, built in one repeater. It has no
  action on purpose: the hardware moves a real trapdoor.
  - Trapdoor: closed (closed stop `OPEN`), open (open stop `OPEN`), half raised
    (both `CLOSED`), else `?`, including both `OPEN`.
  - Spa: down (`OPEN`, ground line above the tub), not down (`CLOSED`, line
    under it), else `?`.
  - Movement: blinking up or down arrow, dim when both `CLOSED`, else `?`,
    including both `OPEN`. Sources are the `montee` and `descente` channels. Do
    not use `marche`: it is on in both directions.
  - Pause: highlighted (`OPEN`), dim (`CLOSED`), else `?`.
  - Error: check mark (`CLOSED`), red triangle (`OPEN`), else `?`.
  - Each wrapper has a `title` built from the label props. `✗` means inactive.
  - Blinking uses an SVG `animate` child (inline styles cannot define keyframes).

## Known issues / TODO

- Confirmed at the tub: light, Jets 1, Jets 2 speeds 1 and 2, color commands.
  Other controls are not confirmed there.
- The compact layout, the blinking, the hover titles and the power toggle were
  not checked in Main UI.
- Hover titles do not work on touch screens.
- The trapdoor pictograms were not checked against real trapdoor movement.
- Temperatures are sent in °C.

## Placing it on a page

Put it in a block > row > column (width 100). An `oh-masonry` column squeezes it
to about 160px inside a popup (seen 2026-12-29).
