// Smooth turning for a walking character. Visual only: the body on the ground still obeys the controls at once,
// so nothing feels slower. The drawn heading follows on a spring, the head looks first, the body leans into the curve.
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export class Turn {
  constructor(yaw = 0, { time = 0.2, ease = 0.05, lean = 0.055, maxLean = 0.22, head = 0.75 } = {}) { Object.assign(this, { yaw, aim: yaw, rate: 0, lean: 0, head: 0, o: { time, ease, lean, maxLean, head } }); }
  // want: heading of the movement; speed: ground speed in m/s
  step(dt, want, speed) {
    const n = Math.max(1, Math.ceil(dt / 0.008)), h = dt / n, w = 2 / this.o.time;
    for (let i = 0; i < n; i++) {
      this.aim = wrap(this.aim + wrap(want - this.aim) * Math.min(1, h / this.o.ease));                 // the goal itself eases in, so a turn never starts with a jerk
      const d = wrap(this.aim - this.yaw), look = wrap(want - this.yaw);
      this.rate += (d * w * w - 2 * w * this.rate) * h; this.rate = clamp(this.rate, -8, 8); this.yaw = wrap(this.yaw + this.rate * h);     // critically damped: eases in and out, never overshoots
      this.lean += (clamp(-this.rate * speed * this.o.lean, -this.o.maxLean, this.o.maxLean) - this.lean) * Math.min(1, h * 9);
      this.head += (clamp(look * this.o.head, -0.9, 0.9) - this.head) * Math.min(1, h * 14);
    }
    return this;
  }
}
// Weights for idle, walk and run, and how fast the shared step phase moves. Both clips stay in step, so a blend never tangles the legs.
export function locomotion(speed, walk, run) {
  const move = clamp(speed / (walk.speed * 0.5), 0, 1), k = clamp((speed - walk.speed * 1.25) / (run.speed * 0.85 - walk.speed * 1.25), 0, 1);
  const stride = walk.speed * walk.time * (1 - k) + run.speed * run.time * k;            // metres per full cycle
  return { idle: 1 - move, walk: move * (1 - k), run: move * k, phaseRate: speed / stride };
}
