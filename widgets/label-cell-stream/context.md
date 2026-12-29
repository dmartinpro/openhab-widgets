# Label-Cell-Stream

## Purpose

Cell-sized tile (same metrics as `Label-Cell-Background` / `oh-label-cell`)
whose background is a live low-fps image stream (Frigate MJPEG). Title
top-left; tap navigates to `actionPage`.

## Items / Groups used

None.

## Config parameters

`streamUrl` (required), `desc`, `actionPage`, `overlay` (default 0.35),
`reconnectSeconds` (default 60).

## Layout notes

CSS grid stack: `iframe` (`srcdoc`, `pointer-events: none` so taps reach the link), dark
overlay `div`, title `div`, all on `grid-area: 1 / 1`, painted in DOM order.
Root `oh-link` (opacity 1) is the click target. Card background color shows
through if the stream fails to load.

## Self-healing stream

A plain MJPEG `<img>` dies silently (proxy/camera timeout, device sleep) and
never reconnects, leaving only the dark tile. The `srcdoc` iframe holds a tiny
script that loads the stream into an offscreen `Image`, swaps it in on load,
and re-opens it every `reconnectSeconds`, 5 s after an error, and when the
page becomes visible again. No backing Item needed. (The script uses
`position: absolute` inside the iframe's own document only.)
**Not yet verified live:** that Main UI passes `srcdoc` through as an attribute.

## Known issues / TODO

Needs the browser to be allowed to fetch the stream (Frigate sits behind the
same auth; works when logged in). The stream runs for as long as the page is
open; keep `fps` low in the URL. Do not put real camera hostnames/URLs in this
repo; they are set only in the deployed page.
