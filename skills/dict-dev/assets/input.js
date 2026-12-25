// Keyboard, mouse, touch and controller, all turned into the same few commands.
const TAP = 0.25, SLOP = 10, RING = 52, DEAD = 0.16;
export class Input {
  /** `on` gets: tap(x,y), paint(x,y,first), follow(x,y), orbit(dx,dy), zoom(factor), press(), and thing(x,y) says whether something usable lies there. */
  constructor(canvas, on) {
    Object.assign(this, { on, keys: new Set(), touches: new Map(), stick: null, mouse: null, hold: new Set(), device: matchMedia('(pointer: coarse)').matches ? 'touch' : 'mouse', hover: null, pinch: 0, padA: false });
    addEventListener('keydown', e => { if (e.target.matches?.('input,textarea,select')) return; if (/^(Arrow|Space)/.test(e.code)) e.preventDefault(); if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return; this.device = 'keys'; this.keys.add(e.code); if (e.code === 'Space' || e.code === 'KeyE') { this.hold.add(e.code); on.press(); } });
    addEventListener('keyup', e => { this.keys.delete(e.code); this.hold.delete(e.code); });
    // Keys that are down when the window loses focus never send "up". Forget them, or the character runs on alone.
    addEventListener('blur', () => this.clear()); document.addEventListener('visibilitychange', () => document.hidden && this.clear());
    // Inside another page the keyboard belongs to that page until the game takes it. Never cancel pointerdown: that blocks the focus.
    addEventListener('pointerdown', () => window.focus(), true);
    canvas.addEventListener('pointerdown', e => {
      try { canvas.setPointerCapture(e.pointerId); } catch { /* already gone */ }
      const p = { x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: performance.now(), kind: 'tap' };
      if (e.pointerType !== 'touch') { this.device = 'mouse'; this.mouse = p; p.kind = e.button === 0 ? on.thing(p.x, p.y) ? 'paint' : 'follow' : 'orbit'; if (p.kind === 'follow') on.tap(p.x, p.y); if (p.kind === 'paint') on.paint(p.x, p.y, true); return; }
      this.device = 'touch'; this.touches.set(e.pointerId, p); p.zone = e.clientX < innerWidth * 0.5 && e.clientY > innerHeight * 0.4; p.thing = on.thing(p.x, p.y);
      const free = [...this.touches.values()].filter(t => t.kind !== 'stick'); if (free.length === 2 && !this.stick) { free.forEach(t => t.kind = 'pinch'); this.pinch = Math.hypot(free[0].x - free[1].x, free[0].y - free[1].y); }
    });
    canvas.addEventListener('pointermove', e => {
      const p = e.pointerType === 'touch' ? this.touches.get(e.pointerId) : this.mouse; if (!p) { if (e.pointerType !== 'touch') this.hover = { x: e.clientX, y: e.clientY }; return; }
      const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY; if (e.pointerType !== 'touch') this.hover = { x: p.x, y: p.y };
      if (p.kind === 'tap' && Math.hypot(p.x - p.sx, p.y - p.sy) > SLOP) { if (p.zone && !this.stick) { p.kind = 'stick'; this.stick = { x: p.sx, y: p.sy, dx: 0, dy: 0, p }; } else if (p.thing) { p.kind = 'paint'; on.paint(p.sx, p.sy, true); } else p.kind = 'orbit'; }
      if (p.kind === 'stick') this.drag(p); else if (p.kind === 'orbit') on.orbit(dx, dy);
      else if (p.kind === 'paint') { const n = Math.ceil(Math.hypot(dx, dy) / 12); for (let i = 1; i <= n; i++) on.paint(p.x - dx * (1 - i / n), p.y - dy * (1 - i / n), false); }
      else if (p.kind === 'pinch') { const [a, b] = [...this.touches.values()].filter(t => t.kind === 'pinch'); if (b) { const d = Math.hypot(a.x - b.x, a.y - b.y); on.zoom(this.pinch / Math.max(1, d)); on.orbit(dx / 2, dy / 2); this.pinch = d; } }
    });
    const up = e => { if (e.pointerType !== 'touch') { this.mouse = null; return; } const p = this.touches.get(e.pointerId); this.touches.delete(e.pointerId); if (!p) return; if (p.kind === 'stick') this.stick = null; if (p.kind === 'tap' && e.type === 'pointerup') { if (p.thing) on.paint(p.x, p.y, true); else on.tap(p.x, p.y); } };
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up); canvas.addEventListener('pointerleave', () => this.hover = null);
    canvas.addEventListener('wheel', e => { e.preventDefault(); on.zoom(Math.exp(e.deltaY * 0.001)); }, { passive: false }); canvas.addEventListener('contextmenu', e => e.preventDefault()); for (const g of ['gesturestart', 'dblclick']) document.addEventListener(g, e => e.preventDefault());
  }
  /** The ring appears under the thumb and is pulled along when the thumb goes further. */
  drag(p) { const s = this.stick, x = p.x - s.x, y = p.y - s.y, l = Math.hypot(x, y); if (l > RING) { s.x += x / l * (l - RING); s.y += y / l * (l - RING); } const a = p.x - s.x, b = p.y - s.y, d = Math.hypot(a, b) / RING, k = d < DEAD ? 0 : Math.min(1, (d - DEAD) / (0.72 - DEAD)); s.dx = d ? a / RING / d * k : 0; s.dy = d ? b / RING / d * k : 0; }
  /** An on-screen button. It listens to its own pointer, so it works while the other thumb steers. */
  button(el) { el.addEventListener('pointerdown', e => { try { el.setPointerCapture(e.pointerId); } catch { /* already gone */ } if (e.pointerType === 'touch') this.device = 'touch'; this.hold.add('button'); this.on.press(); }); for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) el.addEventListener(t, () => this.hold.delete('button')); el.addEventListener('contextmenu', e => e.preventDefault()); }
  clear() { this.keys.clear(); this.hold.clear(); this.touches.clear(); this.stick = null; this.mouse = null; }
  get holding() { return this.hold.size > 0; }
  /** Direction on the screen, x right and y down, never longer than 1. */
  read() {
    const k = this.keys, h = (...c) => c.some(q => k.has(q)) ? 1 : 0; let x = h('KeyD', 'ArrowRight') - h('KeyA', 'ArrowLeft'), y = h('KeyS', 'ArrowDown') - h('KeyW', 'ArrowUp');
    if (this.stick) { x = this.stick.dx; y = this.stick.dy; }
    for (const g of navigator.getGamepads?.() ?? []) { if (!g) continue; const a = g.axes[0] ?? 0, b = g.axes[1] ?? 0, l = Math.hypot(a, b); if (l > 0.2) { const q = Math.min(1, (l - 0.2) / 0.7) / l; x = a * q; y = b * q; this.device = 'pad'; } const on = !!g.buttons[0]?.pressed; if (on && !this.padA) this.on.press(); if (on) this.hold.add('pad'); else this.hold.delete('pad'); this.padA = on; break; }
    const l = Math.hypot(x, y); return l > 1 ? { x: x / l, y: y / l } : { x, y };
  }
  /** Mouse held on the ground: the character keeps walking towards the pointer. */
  get follow() { const m = this.mouse; return m?.kind === 'follow' && performance.now() - m.t > TAP * 1000 ? m : null; }
}
