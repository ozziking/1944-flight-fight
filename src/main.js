import './style.css';
import { Game } from './game.js';

const canvas = document.getElementById('game');
const overlay = document.getElementById('overlay');
const startBtn = document.getElementById('start-btn');

const hud = {
  score: document.getElementById('score'),
  wave: document.getElementById('wave'),
  lives: document.getElementById('lives'),
};

const game = new Game(canvas, hud);

function showMenu(html) {
  overlay.classList.remove('hidden');
  if (html) overlay.innerHTML = html;
}

function hideMenu() {
  overlay.classList.add('hidden');
}

function launch() {
  hideMenu();
  game.start();
}

startBtn.addEventListener('click', launch);

game.onGameOver = (score, wave) => {
  showMenu(`
    <h1>MISSION <span>DOWN</span></h1>
    <p class="tagline">Your fighter was shot down over the channel.</p>
    <p class="final-score">Final score: ${score} &middot; Reached wave ${wave}</p>
    <button id="restart-btn" type="button">Fly Again</button>
  `);
  document.getElementById('restart-btn').addEventListener('click', () => {
    // rebuild the original menu markup by reloading the launch flow
    launch();
  });
};

game.onPauseChange = (paused) => {
  if (paused) {
    showMenu(`
      <h1>PAUSED</h1>
      <p class="tagline">Press <kbd>P</kbd> to resume.</p>
      <button id="resume-btn" type="button">Resume</button>
    `);
    document.getElementById('resume-btn').addEventListener('click', () => {
      hideMenu();
      game.togglePause();
    });
  } else {
    hideMenu();
  }
};
