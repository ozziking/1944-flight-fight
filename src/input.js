const KEY_MAP = {
  ArrowLeft: 'left',
  KeyA: 'left',
  ArrowRight: 'right',
  KeyD: 'right',
  ArrowUp: 'up',
  KeyW: 'up',
  ArrowDown: 'down',
  KeyS: 'down',
  Space: 'fire',
};

export class Input {
  constructor() {
    this.state = { left: false, right: false, up: false, down: false, fire: false };
    this.onPause = null;

    this._down = (e) => {
      if (e.code === 'KeyP') {
        if (this.onPause) this.onPause();
        return;
      }
      const action = KEY_MAP[e.code];
      if (action) {
        this.state[action] = true;
        e.preventDefault();
      }
    };

    this._up = (e) => {
      const action = KEY_MAP[e.code];
      if (action) {
        this.state[action] = false;
        e.preventDefault();
      }
    };

    window.addEventListener('keydown', this._down);
    window.addEventListener('keyup', this._up);
  }

  reset() {
    for (const key of Object.keys(this.state)) this.state[key] = false;
  }

  destroy() {
    window.removeEventListener('keydown', this._down);
    window.removeEventListener('keyup', this._up);
  }
}
