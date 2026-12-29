# diagral-alarm-cell

## Purpose

Compact dashboard "cell" (120px card, same shell as
[navimow-widget-compact](../navimow-widget-compact/context.md)) summarizing
the Diagral alarm state. Tapping it opens the regular
[diagral-alarm-controller](../diagral-alarm-controller/context.md) in a popup
(or sheet), so the full pie-chart control is one tap away from a page like
Overview.

The point of the split: the cell passes `allowDisarm` (default **off**) to the
controller, so a wall touchscreen showing this cell can only **arm** the
alarm. See the controller's "Sixth follow-up" for how that switch works.

## What the cell shows

- A centered shield icon: red when at least one configured zone is armed,
  green otherwise.
- Below it, one rounded chip per configured zone (up to 4, equal width): the
  zone's icon on the first line, its label on the second (truncated with an
  ellipsis when too long). Chip background is red when that zone is armed,
  green when it is not.

State comes from the zone `active` Switch items only (read-only). The chips
come from an `oh-repeater` with `fragment: true` so they are direct flex
children of the chip row.

## Items / config parameters

All passed in via `props`. They are the same as the controller's, because the
cell forwards them to it via `actionModalConfig` (the popup widget gets no
other way to receive them):

| Prop | Notes |
|---|---|
| `activateGroupsItem`, `disableGroupsItem` | Required. Batch String items. Not used by the cell, forwarded |
| `allowDisarm` | Boolean, default `false`. Forwarded. Set `false` explicitly on kiosk/wall pages |
| `zone1Item`..`zone4Item`, `zone1GroupId`..`zone4GroupId` | Zone 1 required, others optional |
| `zoneNLabel`, `zoneNIcon` | Defaults repeated here (`Zone N`, controller's icons): a forwarded `undefined` would otherwise bypass the controller's own defaults |
| `armedStatusItem` | Optional, forwarded only |
| `modalType` | `popup` (default) or `sheet` |
| `modalWidget` | Widget opened on tap, default `widget:diagral_alarm_controller` |

## Notes

- Expressions are inline (no `oh-context` functions, no spread), same limits
  as the controller, see CLAUDE.md. Redesigned once: the first version was a
  title + "Disarmed/Armed/Partial N/M" text, replaced by the shield + chips.
- `allowDisarm` is forwarded as-is; the controller only enables disarming for
  boolean `true` or the string `'true'`, so an unset value is safe.
- Not click-tested beyond opening the popup (real alarm).
