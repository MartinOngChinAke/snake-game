# Pocket Snake

A retro pocket-phone take on Snake, built as an installable Progressive Web App. It's a single static page with no build step and no dependencies.

## Features

- **Classic mode:** walls are deadly. Eat, grow, don't bite yourself.
- **Arcade mode:** wrap-around edges, power-ups (Slow-mo, Shrink, 2x score, Ghost), and a new wall layout every 5 snacks.
- Easy / Normal / Hard speeds, and the snake speeds up as it grows.
- Swipe anywhere to steer on touch screens. Arrow keys or WASD on a keyboard, Space to pause.
- High scores saved per mode and speed, plus toggleable sound and vibration.
- Installable, and playable offline once it has been opened.

## Project layout

```
index.html              the whole game (HTML, CSS, JS)
manifest.webmanifest    PWA manifest
sw.js                   service worker (offline cache)
icons/                  app icons (SVG sources + generated PNGs)
scripts/make-icons.py   regenerates the PNG icons from the design
vercel.json             headers for the service worker, manifest and icons
```

## Run locally

Service workers need `http://localhost` or HTTPS, so serve the folder instead of opening the file directly:

```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

## Deploy to Vercel

1. Import this repo in Vercel (**Add New → Project**).
2. Leave **Framework Preset** on *Other*, with no build command and the output directory as the repo root.
3. Deploy. Pushes to `main` redeploy automatically.

Or from the CLI: `npx vercel --prod`.

## Installing the app

- **Android / Chrome / Edge:** tap **Install app** on the start screen, or use the browser's install menu.
- **iPhone / iPad (Safari):** tap Share, then **Add to Home Screen**.

## Updating

When you change `index.html` or the icons, bump `VERSION` in `sw.js` so installed copies pick up the new files.

To change the icon, edit `scripts/make-icons.py` and run `python3 scripts/make-icons.py` (it needs `rsvg-convert`).
