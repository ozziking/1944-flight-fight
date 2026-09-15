# 1944 Flight Fight

A fast-paced WWII air-combat arcade shooter for the browser, built with plain
HTML5 canvas and bundled with [Vite](https://vitejs.dev/). Pilot your fighter,
dodge enemy fire, and clear wave after wave of incoming planes.

## Gameplay

- **Move:** Arrow keys or `W` `A` `S` `D`
- **Fire:** `Space`
- **Pause:** `P`

Destroy enemy planes to score points. Each cleared wave gets faster and more
aggressive. You have three hull points — lose them all and the mission is over.

## Requirements

- [Node.js](https://nodejs.org/) 20+ (developed against Node 22)
- npm 10+

## Getting started

```bash
npm install      # install dependencies
npm run dev      # start the Vite dev server on http://localhost:5173
```

Then open http://localhost:5173 in your browser.

## Other scripts

```bash
npm run build    # produce a production bundle in dist/
npm run preview  # serve the production build on http://localhost:4173
```

## Project structure

```
index.html          # page shell, HUD, and start overlay
src/main.js         # entry point; wires the UI to the game
src/game.js         # game loop, state machine, spawning, rendering
src/entities.js     # Player, Enemy, Bullet, Particle, collision helper
src/input.js        # keyboard input handling
src/style.css       # HUD and menu styling
vite.config.js      # dev/preview server configuration
```
