export class Bullet {
  constructor(x, y, vy, friendly) {
    this.x = x;
    this.y = y;
    this.vy = vy;
    this.friendly = friendly;
    this.w = 4;
    this.h = 12;
    this.dead = false;
  }

  update(dt, height) {
    this.y += this.vy * dt;
    if (this.y < -this.h || this.y > height + this.h) this.dead = true;
  }

  draw(ctx) {
    ctx.fillStyle = this.friendly ? '#ffd447' : '#ff5a4d';
    ctx.fillRect(this.x - this.w / 2, this.y - this.h / 2, this.w, this.h);
  }
}

export class Player {
  constructor(x, y) {
    this.x = x;
    this.y = y;
    this.w = 44;
    this.h = 40;
    this.speed = 340;
    this.cooldown = 0;
    this.fireRate = 0.22;
    this.lives = 3;
    this.invuln = 0;
  }

  update(dt, input, bounds) {
    const s = this.speed * dt;
    if (input.left) this.x -= s;
    if (input.right) this.x += s;
    if (input.up) this.y -= s;
    if (input.down) this.y += s;

    const half = this.w / 2;
    this.x = Math.max(half, Math.min(bounds.width - half, this.x));
    this.y = Math.max(this.h / 2, Math.min(bounds.height - this.h / 2, this.y));

    this.cooldown = Math.max(0, this.cooldown - dt);
    this.invuln = Math.max(0, this.invuln - dt);
  }

  tryFire() {
    if (this.cooldown > 0) return null;
    this.cooldown = this.fireRate;
    return new Bullet(this.x, this.y - this.h / 2, -520, true);
  }

  hit() {
    if (this.invuln > 0) return false;
    this.lives -= 1;
    this.invuln = 1.5;
    return true;
  }

  draw(ctx) {
    if (this.invuln > 0 && Math.floor(this.invuln * 12) % 2 === 0) return;
    ctx.save();
    ctx.translate(this.x, this.y);
    // fuselage
    ctx.fillStyle = '#cfe3ff';
    ctx.beginPath();
    ctx.moveTo(0, -this.h / 2);
    ctx.lineTo(6, this.h / 2);
    ctx.lineTo(-6, this.h / 2);
    ctx.closePath();
    ctx.fill();
    // wings
    ctx.fillStyle = '#9ab8dd';
    ctx.fillRect(-this.w / 2, 2, this.w, 8);
    // tail
    ctx.fillRect(-10, this.h / 2 - 6, 20, 5);
    // cockpit
    ctx.fillStyle = '#ffd447';
    ctx.beginPath();
    ctx.arc(0, -4, 4, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
}

export class Enemy {
  constructor(x, y, opts = {}) {
    this.x = x;
    this.y = y;
    this.w = 38;
    this.h = 34;
    this.vy = opts.vy ?? 70;
    this.amp = opts.amp ?? 60;
    this.freq = opts.freq ?? 1.5;
    this.baseX = x;
    this.t = Math.random() * Math.PI * 2;
    this.hp = opts.hp ?? 1;
    this.fireChance = opts.fireChance ?? 0.4;
    this.fireTimer = 1 + Math.random() * 2;
    this.dead = false;
    this.points = opts.points ?? 100;
  }

  update(dt, height) {
    this.t += dt;
    this.y += this.vy * dt;
    this.x = this.baseX + Math.sin(this.t * this.freq) * this.amp;
    this.fireTimer -= dt;
    if (this.y > height + this.h) this.dead = true;
  }

  tryFire() {
    if (this.fireTimer > 0) return null;
    this.fireTimer = 1.4 + Math.random() * 1.8;
    if (Math.random() > this.fireChance) return null;
    return new Bullet(this.x, this.y + this.h / 2, 260, false);
  }

  draw(ctx) {
    ctx.save();
    ctx.translate(this.x, this.y);
    ctx.fillStyle = '#3f7d4f';
    ctx.beginPath();
    ctx.moveTo(0, this.h / 2);
    ctx.lineTo(8, -this.h / 2);
    ctx.lineTo(-8, -this.h / 2);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = '#5aa06a';
    ctx.fillRect(-this.w / 2, -6, this.w, 8);
    ctx.fillStyle = '#ff5a4d';
    ctx.beginPath();
    ctx.arc(0, 2, 3.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
}

export class Particle {
  constructor(x, y) {
    this.x = x;
    this.y = y;
    const a = Math.random() * Math.PI * 2;
    const sp = 40 + Math.random() * 160;
    this.vx = Math.cos(a) * sp;
    this.vy = Math.sin(a) * sp;
    this.life = 0.4 + Math.random() * 0.4;
    this.maxLife = this.life;
    this.dead = false;
  }

  update(dt) {
    this.x += this.vx * dt;
    this.y += this.vy * dt;
    this.life -= dt;
    if (this.life <= 0) this.dead = true;
  }

  draw(ctx) {
    const alpha = Math.max(0, this.life / this.maxLife);
    ctx.fillStyle = `rgba(255, ${120 + Math.floor(120 * alpha)}, 60, ${alpha})`;
    const size = 2 + 4 * alpha;
    ctx.fillRect(this.x - size / 2, this.y - size / 2, size, size);
  }
}

export function collides(a, b) {
  return (
    Math.abs(a.x - b.x) < (a.w + b.w) / 2 &&
    Math.abs(a.y - b.y) < (a.h + b.h) / 2
  );
}
