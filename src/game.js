import { Player, Enemy, Particle, collides } from './entities.js';
import { Input } from './input.js';

const STATE = { MENU: 'menu', PLAYING: 'playing', PAUSED: 'paused', OVER: 'over' };

export class Game {
  constructor(canvas, hud) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.width = canvas.width;
    this.height = canvas.height;
    this.hud = hud;

    this.input = new Input();
    this.input.onPause = () => this.togglePause();

    this.state = STATE.MENU;
    this.lastTime = 0;
    this._loop = this._loop.bind(this);

    this._initStars();
    this.reset();
    requestAnimationFrame(this._loop);
  }

  _initStars() {
    this.stars = [];
    for (let i = 0; i < 70; i++) {
      this.stars.push({
        x: Math.random() * this.width,
        y: Math.random() * this.height,
        speed: 20 + Math.random() * 60,
        size: Math.random() < 0.85 ? 1 : 2,
      });
    }
  }

  reset() {
    this.player = new Player(this.width / 2, this.height - 70);
    this.bullets = [];
    this.enemyBullets = [];
    this.enemies = [];
    this.particles = [];
    this.score = 0;
    this.wave = 1;
    this.spawnTimer = 0;
    this.spawnInterval = 1.4;
    this.enemiesRemaining = this._waveCount(this.wave);
    this._syncHud();
  }

  _waveCount(wave) {
    return 6 + wave * 2;
  }

  start() {
    this.reset();
    this.state = STATE.PLAYING;
    this.input.reset();
  }

  togglePause() {
    if (this.state === STATE.PLAYING) this.state = STATE.PAUSED;
    else if (this.state === STATE.PAUSED) this.state = STATE.PLAYING;
    if (this.onPauseChange) this.onPauseChange(this.state === STATE.PAUSED);
  }

  _spawnEnemy() {
    const margin = 60;
    const x = margin + Math.random() * (this.width - margin * 2);
    const difficulty = this.wave - 1;
    this.enemies.push(
      new Enemy(x, -30, {
        vy: 60 + difficulty * 10 + Math.random() * 30,
        amp: 30 + Math.random() * 70,
        freq: 1 + Math.random() * 1.5,
        hp: 1 + (Math.random() < difficulty * 0.12 ? 1 : 0),
        fireChance: Math.min(0.85, 0.35 + difficulty * 0.05),
        points: 100,
      })
    );
  }

  _explode(x, y, count = 14) {
    for (let i = 0; i < count; i++) this.particles.push(new Particle(x, y));
  }

  _loop(time) {
    const dt = Math.min(0.05, (time - this.lastTime) / 1000 || 0);
    this.lastTime = time;

    if (this.state === STATE.PLAYING) this._update(dt);
    this._render();
    requestAnimationFrame(this._loop);
  }

  _update(dt) {
    this.player.update(dt, this.input.state, this);
    if (this.input.state.fire) {
      const b = this.player.tryFire();
      if (b) this.bullets.push(b);
    }

    // spawning
    this.spawnTimer -= dt;
    if (this.spawnTimer <= 0 && this.enemiesRemaining > 0) {
      this._spawnEnemy();
      this.enemiesRemaining -= 1;
      this.spawnTimer = Math.max(0.4, this.spawnInterval - this.wave * 0.05);
    }

    // advance wave when cleared
    if (this.enemiesRemaining === 0 && this.enemies.length === 0) {
      this.wave += 1;
      this.enemiesRemaining = this._waveCount(this.wave);
      this.spawnTimer = 1.2;
      this._syncHud();
    }

    for (const b of this.bullets) b.update(dt, this.height);
    for (const b of this.enemyBullets) b.update(dt, this.height);
    for (const p of this.particles) p.update(dt);

    for (const e of this.enemies) {
      e.update(dt, this.height);
      const shot = e.tryFire();
      if (shot) this.enemyBullets.push(shot);
    }

    this._handleCollisions();

    this.bullets = this.bullets.filter((b) => !b.dead);
    this.enemyBullets = this.enemyBullets.filter((b) => !b.dead);
    this.enemies = this.enemies.filter((e) => !e.dead);
    this.particles = this.particles.filter((p) => !p.dead);
  }

  _handleCollisions() {
    for (const b of this.bullets) {
      for (const e of this.enemies) {
        if (e.dead || b.dead) continue;
        if (collides(b, e)) {
          b.dead = true;
          e.hp -= 1;
          if (e.hp <= 0) {
            e.dead = true;
            this.score += e.points;
            this._explode(e.x, e.y);
            this._syncHud();
          }
        }
      }
    }

    for (const b of this.enemyBullets) {
      if (collides(b, this.player)) {
        b.dead = true;
        this._damagePlayer();
      }
    }

    for (const e of this.enemies) {
      if (!e.dead && collides(e, this.player)) {
        e.dead = true;
        this._explode(e.x, e.y);
        this._damagePlayer();
      }
    }
  }

  _damagePlayer() {
    if (this.player.hit()) {
      this._explode(this.player.x, this.player.y, 20);
      this._syncHud();
      if (this.player.lives <= 0) {
        this.state = STATE.OVER;
        if (this.onGameOver) this.onGameOver(this.score, this.wave);
      }
    }
  }

  _syncHud() {
    if (!this.hud) return;
    this.hud.score.textContent = this.score;
    this.hud.wave.textContent = this.wave;
    this.hud.lives.textContent = '▮'.repeat(Math.max(0, this.player.lives));
  }

  _render() {
    const ctx = this.ctx;
    const grad = ctx.createLinearGradient(0, 0, 0, this.height);
    grad.addColorStop(0, '#0a1a2f');
    grad.addColorStop(1, '#16466b');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, this.width, this.height);

    // parallax stars / clouds
    ctx.fillStyle = 'rgba(255,255,255,0.5)';
    for (const s of this.stars) {
      if (this.state === STATE.PLAYING) {
        s.y += s.speed * 0.016;
        if (s.y > this.height) {
          s.y = -2;
          s.x = Math.random() * this.width;
        }
      }
      ctx.fillRect(s.x, s.y, s.size, s.size);
    }

    for (const p of this.particles) p.draw(ctx);
    for (const b of this.bullets) b.draw(ctx);
    for (const b of this.enemyBullets) b.draw(ctx);
    for (const e of this.enemies) e.draw(ctx);

    if (this.state === STATE.PLAYING || this.state === STATE.PAUSED) {
      this.player.draw(ctx);
    }

    if (this.state === STATE.PAUSED) {
      ctx.fillStyle = 'rgba(0,0,0,0.5)';
      ctx.fillRect(0, 0, this.width, this.height);
      ctx.fillStyle = '#ffd447';
      ctx.font = 'bold 46px "Trebuchet MS", sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText('PAUSED', this.width / 2, this.height / 2);
    }
  }
}
