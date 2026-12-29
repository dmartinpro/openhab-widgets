# Diagral Alarm Cell

A compact Main UI cell showing the Diagral alarm state: a centered shield
(green = nothing armed, red = something armed) and one chip per zone (icon +
label, green or red). Tapping it opens the
[Diagral Alarm Controller](../diagral-alarm-controller/README.md) in a popup.

By default the popup runs the controller with **"Disarm alarm" off**, so it
can only arm the alarm, which is the safe setting for a wall touchscreen.

## Setup

1. Install the controller widget first (it is what the popup opens), plus its
   Items (see its README).
2. In Main UI, go to **Developer Tools → Widgets → +** and paste in
   [`widget.yaml`](widget.yaml).
3. Add it to a page (for example next to other cells in an `oh-grid-cells`)
   and set the same item / group ID / label parameters as the controller.
   Leave **Disarm alarm** off (default) unless the page may disarm.

## Parameters

Same item, group ID, label and icon parameters as the controller (zone 1
required, zones 2-4 optional), plus:

| Parameter | Default | Description |
|---|---|---|
| `allowDisarm` | `false` | Forwarded to the popup controller |
| `modalType` | `popup` | `popup` or `sheet` |
| `modalWidget` | `widget:diagral_alarm_controller` | Widget opened on tap |

See [context.md](context.md) for design notes.
