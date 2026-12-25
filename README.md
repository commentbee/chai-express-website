# Chai Express website

Landing page and privacy policy for the Android game Chai Express, by Planetorb. Plain HTML and CSS, with no scripts, cookies or build step.

- `index.html`: landing page
- `privacy/index.html`: privacy policy, served at `/privacy`
- `404.html`: page not found
- `vercel.json`: Vercel settings

To look at it on your computer, run `python -m http.server 8765` in this folder and open http://localhost:8765.

`tools/images.py` rebuilds `img/` from the game's artwork, which is not in this repository.

The game's name, artwork and text belong to Planetorb.
