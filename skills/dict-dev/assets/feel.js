// The rules of moving and acting. No drawing and no browser in here, so it can be tested alone.

/** Every number that shapes the feel. Lengths in metres, times in seconds. */
export const FEEL = {
  speed: 5, up: 0.09, down: 0.07, reverse: 1.8, turn: 16, radius: 0.32,
  reach: 1.25, reachKey: 1.75, buffer: 0.2,
  contact: 0.11, free: 0.17, act: 0.34, actSpeed: 0.55,
  walkStride: 0.42, runStride: 0.86, walkPlant: 0.6, runPlant: 0.38,
};
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;
export const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
/** Smoothing that gives the same result at 30, 60 and 144 pictures a second. */
export const damp = (v, to, rate, dt) => to + (v - to) * Math.exp(-rate * dt);

/** Solid things are circles {x,z,r} or boxes {x,z,w,d}. Walking into one slides along it. */
export class World {
  constructor(bounds, solids) { this.b = bounds; this.solids = solids; this.cell = 0.4; this.w = Math.ceil((bounds.x1 - bounds.x0) / this.cell); this.h = Math.ceil((bounds.z1 - bounds.z0) / this.cell); this.free = []; for (let j = 0; j < this.h; j++) for (let i = 0; i < this.w; i++) this.free.push(!this.hits(...this.mid(i, j), FEEL.radius + 0.06)); }
  mid(i, j) { return [this.b.x0 + (i + 0.5) * this.cell, this.b.z0 + (j + 0.5) * this.cell]; }
  hits(x, z, r) { return this.solids.some(s => s.r ? Math.hypot(x - s.x, z - s.z) < s.r + r : Math.hypot(Math.max(0, Math.abs(x - s.x) - s.w / 2), Math.max(0, Math.abs(z - s.z) - s.d / 2)) < r); }
  push(p, r) {
    for (let n = 0; n < 2; n++) for (const s of this.solids) {
      if (s.r) { const dx = p.x - s.x, dz = p.z - s.z, d = Math.hypot(dx, dz), m = s.r + r; if (d < m) { p.x = s.x + (d ? dx / d : 1) * m; p.z = s.z + (d ? dz / d : 0) * m; } continue; }
      const cx = clamp(p.x, s.x - s.w / 2, s.x + s.w / 2), cz = clamp(p.z, s.z - s.d / 2, s.z + s.d / 2), dx = p.x - cx, dz = p.z - cz, d = Math.hypot(dx, dz);
      if (d > 0 && d < r) { p.x = cx + dx / d * r; p.z = cz + dz / d * r; }
      else if (!d) { const ox = s.w / 2 + r - Math.abs(p.x - s.x), oz = s.d / 2 + r - Math.abs(p.z - s.z); if (ox < oz) p.x += Math.sign(p.x - s.x || 1) * ox; else p.z += Math.sign(p.z - s.z || 1) * oz; }
    }
    p.x = clamp(p.x, this.b.x0 + r, this.b.x1 - r); p.z = clamp(p.z, this.b.z0 + r, this.b.z1 - r);
  }
  clear(ax, az, bx, bz) { const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / 0.15); for (let i = 1; i <= n; i++) if (this.hits(lerp(ax, bx, i / n), lerp(az, bz, i / n), FEEL.radius + 0.03)) return false; return true; }
  nearest(x, z) { let best = 0, bd = 1e9; this.free.forEach((ok, k) => { if (!ok) return; const [a, b] = this.mid(k % this.w, Math.floor(k / this.w)), d = Math.hypot(a - x, b - z); if (d < bd) { bd = d; best = k; } }); return best; }
  /** Shortest way around everything, as few straight pieces. */
  route(ax, az, bx, bz) {
    if (this.hits(bx, bz, FEEL.radius)) [bx, bz] = this.mid(...(k => [k % this.w, Math.floor(k / this.w)])(this.nearest(bx, bz)));
    if (this.clear(ax, az, bx, bz)) return [{ x: bx, z: bz }];
    const from = this.nearest(ax, az), to = this.nearest(bx, bz), cost = new Float32Array(this.free.length).fill(1e9), prev = new Int32Array(this.free.length).fill(-1), open = new Map([[from, 0]]), h = k => Math.hypot(k % this.w - to % this.w, Math.floor(k / this.w) - Math.floor(to / this.w)); cost[from] = 0;
    while (open.size) {
      let k = -1, f = 1e9; for (const [q, v] of open) if (v < f) { f = v; k = q; } open.delete(k); if (k === to) break; const i = k % this.w, j = Math.floor(k / this.w);
      for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) { const x = i + a, y = j + b, q = y * this.w + x; if ((!a && !b) || x < 0 || y < 0 || x >= this.w || y >= this.h || !this.free[q] || (a && b && (!this.free[j * this.w + x] || !this.free[y * this.w + i]))) continue; const c = cost[k] + Math.hypot(a, b); if (c < cost[q] - 1e-6) { cost[q] = c; prev[q] = k; open.set(q, c + h(q)); } }
    }
    const pts = [{ x: bx, z: bz }]; for (let k = prev[to]; k >= 0 && k !== from; k = prev[k]) { const [x, z] = this.mid(k % this.w, Math.floor(k / this.w)); pts.unshift({ x, z }); }
    const out = []; let p = { x: ax, z: az }, i = 0; while (i < pts.length) { let n = i; for (let q = pts.length - 1; q > i; q--) if (this.clear(p.x, p.z, pts[q].x, pts[q].z)) { n = q; break; } p = pts[n]; out.push(p); i = n + 1; } return out;
  }
}

/**
 * One character, two ways to command it, one set of actions.
 * Direct: `wish` is a direction. Pointing: `go` and `queue` hold jobs. A direction always wins and drops the jobs at once.
 * A thing to act on is {id,x,z,ready}. `onAct(thing)` runs at the moment of contact.
 */
export class PlayerCharacter {
  constructor(world, things, feel = FEEL) { Object.assign(this, { world, things, feel, x: 0, z: 0, vx: 0, vz: 0, yaw: 0, act: null, held: 0, tries: 0, jobs: [], path: null, stuck: 0, phase: 0, ev: [] }); this.onAct = () => { }; }
  get speed() { return Math.hypot(this.vx, this.vz); }
  walkTo(x, z) { this.jobs = [{ x, z }]; this.path = null; }
  /** Point at a thing: walk there and use it. With `add`, after what is already planned. */
  use(thing, add = false) { if (this.jobs.some(j => j.thing === thing)) return; if (!add) this.jobs = []; this.jobs.push({ x: thing.x, z: thing.z, thing }); if (this.jobs.length === 1) this.path = null; }
  /** The button or key. A press that comes too early is kept for a moment. */
  press(thing = null) { this.held = this.feel.buffer; this.pick = thing; }
  /** What the button would use now: near, and rather in front than behind. */
  target() { const w = this.held > 0 ? this.pick : null; if (w?.ready && Math.hypot(w.x - this.x, w.z - this.z) <= this.feel.reachKey) return w; let best = null, bs = 1e9; for (const t of this.things) { if (!t.ready) continue; const dx = t.x - this.x, dz = t.z - this.z, d = Math.hypot(dx, dz); if (d > this.feel.reachKey) continue; const s = d + Math.abs(wrap(Math.atan2(dx, dz) - this.yaw)) * 0.45; if (s < bs) { bs = s; best = t; } } return best; }
  start(thing) { this.act = { thing, t: 0, hit: false }; this.held = 0; this.ev.push({ type: 'start', thing }); }
  step(dt, wish, holding = false) {
    const F = this.feel; let mx = wish.x, mz = wish.z; const l = Math.hypot(mx, mz); if (l > 1) { mx /= l; mz /= l; } const direct = l > 0.01; let face = direct ? Math.atan2(mx, mz) : null;
    if (direct) { this.jobs.length = 0; this.path = null; }
    if (this.act) { const a = this.act; a.t += dt; if (a.thing) face = Math.atan2(a.thing.x - this.x, a.thing.z - this.z); if (!a.hit && a.t >= F.contact) { a.hit = true; if (a.thing) this.onAct(a.thing); this.ev.push({ type: a.thing ? 'hit' : 'miss', thing: a.thing }); } if (a.t >= F.act || (a.t >= F.free && (direct || this.jobs.length || this.held > 0 || holding))) this.act = null; }
    this.held = Math.max(0, this.held - dt);
    if (!this.act && (this.held > 0 || holding)) { const t = this.target(); if (t) this.start(t); else if (this.held > 0 && !holding && !(direct && this.things.some(q => q.ready && Math.hypot(q.x - this.x, q.z - this.z) < F.reachKey + this.speed * this.held))) this.start(null); }
    let stop = false; const job = this.jobs[0];
    if (!direct && job) {
      if (job.thing && !job.thing.ready && this.act?.thing !== job.thing) { this.jobs.shift(); this.path = null; }
      else if (job.thing && Math.hypot(job.x - this.x, job.z - this.z) <= F.reach) { if (!this.act) { this.start(job.thing); this.jobs.shift(); this.path = null; } stop = true; }
      else {
        this.path ??= this.world.route(this.x, this.z, job.x, job.z); let p = this.path[0]; while (this.path.length > 1 && Math.hypot(p.x - this.x, p.z - this.z) < 0.25) { this.path.shift(); p = this.path[0]; }
        const dx = p.x - this.x, dz = p.z - this.z, d = Math.hypot(dx, dz), last = this.path.length === 1; if (last && d < 0.06) { this.jobs.shift(); this.path = null; } else { const k = last && !job.thing ? clamp(d / 0.3, 0.15) : 1; mx = dx / d * k; mz = dz / d * k; if (!this.act) face = Math.atan2(dx, dz); }
      }
    }
    if (stop) mx = mz = 0;
    const slow = this.act && this.act.t < F.free ? F.actSpeed : 1, tx = mx * F.speed * slow, tz = mz * F.speed * slow, moving = Math.hypot(tx, tz) > 0.01;
    const back = this.vx * tx + this.vz * tz < 0 ? F.reverse : 1, rate = F.speed / Math.max(1e-4, moving ? F.up : F.down) * back * dt, ex = tx - this.vx, ez = tz - this.vz, e = Math.hypot(ex, ez), k = e > rate ? rate / e : 1; this.vx += ex * k; this.vz += ez * k;
    const ox = this.x, oz = this.z; this.x += this.vx * dt; this.z += this.vz * dt; this.world.push(this, F.radius);
    const went = Math.hypot(this.x - ox, this.z - oz); if (this.jobs.length && moving && went < this.speed * dt * 0.2) { this.stuck += dt; if (this.stuck > 0.4) { this.path = null; this.stuck = 0; if (++this.tries > 3) this.jobs.shift(); } } else { this.stuck = 0; this.tries = 0; }
    if (face !== null) { const d = wrap(face - this.yaw); this.yaw = wrap(this.yaw + clamp(d, -F.turn * dt, F.turn * dt)); }
    // steps follow the ground that was really covered, so running against a wall does not run on the spot
    const g = gait(went / dt, F), was = this.phase; this.phase += went / g.cycle; for (const o of [0, 0.5]) if (Math.floor(this.phase + o) > Math.floor(was + o)) this.ev.push({ type: 'step', side: o ? 1 : -1 });
  }
}
export function gait(speed, F = FEEL) { const k = clamp(speed / F.speed), plant = lerp(F.walkPlant, F.runPlant, k), stride = lerp(F.walkStride, F.runStride, k); return { plant, stride, cycle: stride / plant, k }; }
/** Where one foot is, seen from the body. f: forward, y: up. The planted foot moves back exactly as fast as the body moves on, so it stands still. */
export function foot(phase, g) {
  const p = phase - Math.floor(phase); if (p < g.plant) return { f: g.stride * (0.5 - p / g.plant), y: 0, down: true };
  const u = (p - g.plant) / (1 - g.plant), e = u * u * (3 - 2 * u); return { f: g.stride * (e - 0.5), y: Math.sin(u * Math.PI) * lerp(0.1, 0.27, g.k) * (1 - 0.35 * u), down: false };
}
