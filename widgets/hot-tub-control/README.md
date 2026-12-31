# Hot Tub Control

A Main UI widget (uid `hot_tub_control`) to drive a hot tub from openHAB:
temperature, lights, jets, clean cycle, summer timer, power and energy,
and a read-only trapdoor status.
Built for a Hot Spring Envoy 2014, in a popup or on a phone.

See [`widget.yaml`](widget.yaml) and [`context.md`](context.md).

## What it does

The layout is compact, in three cards: temperature with a column of trapdoor
pictograms on its right, then the controls, then power.

- **Temperature:** a 240° arc from 26 to 40 °C follows the water temperature.
  A red mark shows the target. Below it: current temperature, `−` target `+`
  (0.5 °C steps, 26.5 to 40), then heating state and heater outlet temperature.
- **Arc color:** blue below 34 °C, green from 34 to below 39, red from 39.
- **Lights:** bulb button, seven color dots (the selected one has a thick border),
  intensity `−` `n/3` `+`, and one color cycle button. Each tap on it sends the
  next speed: Off, Slow, Normal, Fast, Off.
- **Jets:** Jets 1 off/on. Jets 2 off/1/2.
- **Modes:** clean cycle, summer timer.
- **Power:** total W and kWh. Tap it to show or hide the detail for heater, pumps,
  circulation pump and total. The detail starts closed.
- **Trapdoor (read-only):** five pictograms, see below. They send no command.

## Trapdoor pictograms

Hover a pictogram to read its meaning. An unknown state shows `?`.

| Pictogram | Shows |
|---|---|
| Trapdoor | Lid flat (closed), lid raised high (open), lid half raised (both end stops inactive) |
| Spa | Ground line above the tub (spa down) or under it (spa not down). No sensor reports "fully up" |
| Movement | Blinking up or down arrow. Dim double chevron when not moving |
| Pause | Two bars, highlighted when paused, dim when not |
| Error | Check mark, or red warning triangle |

Both end stops active, or both movement signals active, shows `?`.

## Prerequisites

- openHAB 5.x.
- A tub with a Hot Spring IQ2020 control board (2014 or later).
- An [ESP-IQ2020](https://github.com/Ylianst/ESP-IQ2020) module (ESP32 with an
  RS485 adapter) wired to that board. Switch the tub's power off to install it.
- The [ESPHome Native API binding](https://github.com/seime/openhab-esphome).
  ESP-IQ2020 itself documents Home Assistant only.

## Items

Each item is a widget parameter. The default name is `Spa_`
plus the suffix below. Change the parameters if your names differ.

| Suffix | Type | Parameter |
|---|---|---|
| `Current_Temperature` | Number:Temperature | `currentTempItem` |
| `Heater_Outlet` | Number:Temperature | `outletTempItem` |
| `Temperature_Target_temperature` | Number:Temperature | `setpointItem` |
| `Lights` | Switch | `lightsItem` |
| `Color_Underwater` | String | `colorItem` |
| `Intensity_Underwater` | Number | `intensityItem` |
| `Color_Cycle_Speed` | String | `cycleSpeedItem` |
| `Jets_1_State` | Switch | `jets1Item` |
| `Jets_2_State` | Switch | `jets2Item` |
| `Jets_2_Speed` | Dimmer (raw 1 or 2) | `jets2SpeedItem` |
| `Clean_Cycle` | Switch | `cleanCycleItem` |
| `Summer_Timer` | Switch | `summerTimerItem` |
| `Heater_Power` | Number:Power | `heaterPowerItem` |
| `Pumps_Power` | Number:Power | `pumpsPowerItem` |
| `Circulation_Pump_Power` | Number:Power | `circPowerItem` |
| `Heater_Energy` | Number:Energy | `heaterEnergyItem` |
| `Pump_Energy` | Number:Energy | `pumpEnergyItem` |
| `Circulation_Pump_Energy` | Number:Energy | `circEnergyItem` |

Trapdoor items are all Contact. `OPEN` means active, `CLOSED` means inactive.
These are the full default names.

| Default item | Meaning | Parameter |
|---|---|---|
| `Trapdoor_Spa_Bas` | Spa down | `spaLowItem` |
| `Trapdoor_Fdc_Ouverture` | Trapdoor open | `openStopItem` |
| `Trapdoor_Fdc_Fermeture` | Trapdoor closed | `closedStopItem` |
| `Trapdoor_Montee` | Up | `upItem` |
| `Trapdoor_Descente` | Down | `downItem` |
| `Trapdoor_Etat_Pause` | Pause | `pauseItem` |
| `Trapdoor_Etat_Erreur` | Error | `errorItem` |

`maxWidth` (text, default `40rem`) limits the widget width.
`Target_Temperature` is a read-only copy of the target and is not used.

## Labels

Every word has an optional text prop, in the **Labels (optional)** group. Some
labels are visible, others only appear on hover (color, intensity, cycle and
pictogram names). An empty prop shows the English default. Only the display changes: commands and
state checks stay the same.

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

## Install

1. Copy the widget in the format the code editor expects (macOS):

   ```bash
   { printf 'version: 1\nwidgets:\n  hot_tub_control:\n'; grep -v '^uid:' widget.yaml | sed 's/^/    /'; } | pbcopy
   ```

2. In Main UI, open **Developer Tools → Widgets**, add a widget, replace all
   the editor text, save.
3. Add `widget:hot_tub_control` to a page inside **block → row → column
   (width 100)**:

   ```yaml
   slots:
     default:
       - component: oh-block
         slots:
           default:
             - component: oh-grid-row
               slots:
                 default:
                   - component: oh-grid-col
                     config:
                       width: "100"
                     slots:
                       default:
                         - component: widget:hot_tub_control
   ```

## How it was built

Requests, in order:

1. Switch the light and the pumps (Jets 2 at speed 1 or 2).
2. Select the light color.
3. Fix the colors (they did not match), show plain squares without names, add
   the clean cycle and power consumption, fit the window.
4. Remove the spa lock and temperature lock.
5. Draw an arc around the current temperature, 26 to 40 °C, with a big value
   under it, then `−` target `+`, a red line across the arc for the target,
   then heating state and outlet temperature. Add a water-jet icon to each pump.
6. Three arc colors: blue from 26 to 34 excluded, green from 34 to 39 excluded,
   red from 39.
7. Add a trapdoor status at the very bottom: spa down and end stops, up, down,
   running, and the error.
8. Rename the end stop chips to "Trapdoor open" and "Trapdoor closed", and make
   every label translatable.
9. Drive "Up" from the `marche` signal, remove "Running", and add "Pause".
   Corrected later: "Up" comes from `montee`, "Down" from `descente`. `marche`
   means moving in either direction.

10. Make the widget much lower: two columns, color dots, a single cycle button,
    trapdoor pictograms, and power detail on demand.

11. Rearrange into three rows: temperature and trapdoor pictograms, controls,
    power.

House rules applied: plain `div`s rather than `f7-*` layout blocks, inline
styles, flexbox, no absolute positioning. The text over the gauge uses a CSS
grid stack: SVG and text share one cell.

## Tricks and pitfalls

- **A speed command alone turns Jets 2 off.** The ESP-IQ2020 fan component
  treats a missing state as off. Send speed and `ON` together. The binding
  merges commands for one fan sent within about 400 ms. The widget does it with
  two nested `oh-link`s: the inner one (speed) fires first, then the outer one
  (`ON`). From a terminal, one `curl` call:

  ```bash
  curl -H 'Content-Type: text/plain' -d 2 http://openhab.local:8080/rest/items/Spa_Jets_2_Speed --next -H 'Content-Type: text/plain' -d ON http://openhab.local:8080/rest/items/Spa_Jets_2_State
  ```

  The speed slider in Main UI sends the speed alone, so it stops the pump.
- **`;` and `&&` can get escaped** when pasted into zsh (`\;`, then 404/400
  errors). `curl --next` avoids both.
- **Colors are shifted by one** on this tub: sending `Blue` lights violet. Each
  dot sends the next name:

  | Dot | Violet | Blue | Cyan | Green | White | Yellow | Red |
  |---|---|---|---|---|---|---|---|
  | Sends | Blue | Cyan | Green | White | Yellow | Red | Violet |

  Check your own tub. If the color list in the ESP module is ever reordered,
  remove the shift.
- **An `oh-masonry` column squeezes the widget** to about 160px in a popup. The
  widget placed directly in the page's default slot rendered blank. Use block →
  row → column.
- **Blinking arrows** use an SVG `animate` child, since inline styles cannot
  define keyframes.
- **Tooltips** need a mouse. On a touch screen, the pictograms have no text.
- **Arc length:** `stroke-dasharray` is `p + ' 200'` with `pathLength: 100`. A
  gap of 100 left a stray dot at the end of the arc. A small dot still shows at
  the start at 26 °C or below.
- **White halo:** a wider white line sits under the red target mark, so the
  mark stays visible on the red arc.
- **Quote values with hex colors.** An unquoted `#` after a space starts a YAML
  comment and silently cuts the value.
- **Editing through a script:** the Main UI editor is CodeMirror 6. Take the
  view from the `.cm-content` element and use `view.dispatch`, since typing can
  add stray brackets. Reach the editor through the app menu, not by URL.
- **After saving, verify:** compare
  `/rest/ui/components/ui:widget/hot_tub_control` with the repo file,
  expressions first. REST calls a parameter's `defaultValue` `default`.
- "Heating" means heater power above 50 W.

## Confirmed and not confirmed

Confirmed at the tub:

- Light on/off.
- Jets 1, and Jets 2 at speed 1 and 2 (tested with REST commands).
- All seven color commands (tested with the earlier square layout).

Not confirmed at the tub:

- Intensity, color cycle speed, clean cycle, summer timer.
- The target `−` / `+` buttons.
- The green and red arc colors: checked by evaluating the expression only.
- The compact layout: not checked in openHAB. Its expressions were evaluated
  with mock items and rendered as static HTML, with placeholder icons.
- The blinking arrows, the hover titles and the power detail toggle in Main UI.
- The trapdoor pictograms: not checked against real trapdoor movement.
