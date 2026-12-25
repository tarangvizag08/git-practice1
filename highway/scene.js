// Highway physics short: every frame is a pure function of (scene, frame), rendered with three.js.
import * as THREE from 'three';

const W = 1080, H = 1920, FPS = 30, V = THREE.Vector3, UP = new V(0, 1, 0);
const out = document.getElementById('out'), g = out.getContext('2d');
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(W, H);
renderer.shadowMap.enabled = true;

const clamp = (u, a = 0, b = 1) => Math.max(a, Math.min(b, u));
const ease = u => { u = clamp(u); return u * u * (3 - 2 * u); };
const lerp = (a, b, u) => a + (b - a) * u;
const rand = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const mat = (c, o = {}) => new THREE.MeshLambertMaterial({ color: c, ...o });
function mesh(geo, m, parent, x = 0, y = 0, z = 0, shadow = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = shadow; o.receiveShadow = true; parent.add(o); return o;
}

// ---------- world ----------
function skyTexture(stops) {
  const c = document.createElement('canvas'); c.width = 4; c.height = 512; const x = c.getContext('2d');
  const gr = x.createLinearGradient(0, 0, 0, 512); stops.forEach((s, i) => gr.addColorStop(s[0], s[1])); x.fillStyle = gr; x.fillRect(0, 0, 4, 512);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function world({ dusk = false, clear = () => true, trees = 140, spread = 150, ground = null } = {}) {
  const scene = new THREE.Scene();
  const haze = dusk ? '#ffb27a' : '#cfe9ff';
  scene.background = skyTexture(dusk ? [[0, '#22285e'], [0.35, '#a3538a'], [0.55, haze]] : [[0, '#2f7fe0'], [0.45, haze], [1, haze]]);
  scene.fog = new THREE.Fog(haze, 120, 420);
  scene.add(new THREE.HemisphereLight(dusk ? '#ffd9c0' : '#eaf5ff', '#4a6b35', dusk ? 1.5 : 1.8));
  const sun = new THREE.DirectionalLight(dusk ? '#ffab66' : '#fff3da', 2.0);
  sun.position.set(40, 70, 25); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.05;
  Object.assign(sun.shadow.camera, { left: -55, right: 55, top: 55, bottom: -55, far: 220 });
  scene.add(sun, sun.target);
  mesh(new THREE.PlaneGeometry(1400, 1400).rotateX(-Math.PI / 2), mat(ground || (dusk ? '#4f7a3c' : '#62a844')), scene, 0, -0.12, 0, false);
  const r = rand(11), trunk = new THREE.CylinderGeometry(0.25, 0.35, 1.6, 6), leaf = new THREE.ConeGeometry(1.7, 4.2, 8);
  const tm = new THREE.InstancedMesh(trunk, mat('#7a5230'), trees), lm = new THREE.InstancedMesh(leaf, mat(dusk ? '#2f5d38' : '#2f8a46'), trees);
  const M = new THREE.Matrix4(); let n = 0;
  for (let k = 0; k < 4000 && n < trees; k++) {
    const x = (r() - .5) * spread * 2, z = (r() - .5) * spread * 2, s = .7 + r() * .9;
    if (!clear(x, z)) continue;
    M.makeScale(s, s, s).setPosition(x, .8 * s, z); tm.setMatrixAt(n, M);
    M.makeScale(s, s, s).setPosition(x, 3.4 * s, z); lm.setMatrixAt(n, M); n++;
  }
  tm.count = lm.count = n; lm.castShadow = true; scene.add(tm, lm);
  for (let i = 0; i < 16; i++) {
    const a = i / 16 * Math.PI * 2 + r() * .3, h = 30 + r() * 40;
    mesh(new THREE.ConeGeometry(60 + r() * 30, h, 7), mat(dusk ? '#5b4a7a' : '#7da1c4'), scene, Math.cos(a) * 340, h / 2 - 4, Math.sin(a) * 340, false);
  }
  return scene;
}

// ---------- roads ----------
// path(s) -> {x, z, h}; heading h increasing turns LEFT. u is the offset to the right of the centre line.
const rightOf = h => new V(-Math.cos(h), 0, Math.sin(h));
const fwdOf = h => new V(Math.sin(h), 0, Math.cos(h));
function ribbon(path, s0, s1, n, offs, height, material, parent) {
  const pos = [], idx = [], m = offs.length;
  for (let i = 0; i <= n; i++) {
    const s = lerp(s0, s1, i / n), p = path(s), r = rightOf(p.h);
    for (const u of offs) pos.push(p.x + r.x * u, height(u, s), p.z + r.z * u);
  }
  for (let i = 0; i < n; i++) for (let j = 0; j < m - 1; j++) {
    const a = i * m + j, b = a + 1, c = a + m, d = c + 1; idx.push(a, b, c, b, d, c);
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  material.side = THREE.DoubleSide;
  return mesh(geo, material, parent, 0, 0, 0, false);
}
const HALF = 5.6;
function road(path, s0, s1, parent, { bank = 0, rails = true, dash = true } = {}) {
  const t = Math.tan(bank), hgt = (u, lift = 0) => (u + HALF) * t + lift, n = Math.ceil((s1 - s0) / 2);
  ribbon(path, s0, s1, n, [-HALF, 0, HALF], u => hgt(u), mat('#3b3f4a'), parent);
  if (bank > 0) ribbon(path, s0, s1, n, [HALF, HALF + .01], (u, s) => u > HALF + .005 ? -0.1 : hgt(HALF), mat('#7d6a55'), parent);
  for (const u of [-HALF + .35, HALF - .5]) ribbon(path, s0, s1, n, [u, u + .18], x => hgt(x, .03), mat('#f4f4f4'), parent);
  if (dash) for (let s = s0; s < s1 - 3; s += 8) ribbon(path, s, s + 3.5, 3, [-.1, .1], x => hgt(x, .035), mat('#ffd23f'), parent);
  if (rails) {
    const u = HALF + .5;
    ribbon(path, s0, s1, n, [u, u + .06], (x, s) => hgt(HALF, x > u + .03 ? .95 : .55), mat('#cfd5df'), parent);
    for (let s = s0; s < s1; s += 4) { const p = path(s), r = rightOf(p.h); mesh(new THREE.BoxGeometry(.14, .95, .14), mat('#8d94a5'), parent, p.x + r.x * u, hgt(HALF, .45), p.z + r.z * u); }
  }
}
const arcPath = R => s => ({ x: R * (1 - Math.cos(s / R)), z: R * Math.sin(s / R), h: s / R });
const linePath = s => ({ x: 0, z: s, h: 0 });

// ---------- cars ----------
function car(color, ghost = false) {
  const group = new THREE.Group(), body = new THREE.Group(); group.add(body);
  const o = ghost ? { transparent: true, opacity: .3, depthWrite: false } : {};
  function slab(pts, width, m) {
    const sh = new THREE.Shape(); pts.forEach((p, i) => i ? sh.lineTo(p[0], p[1]) : sh.moveTo(p[0], p[1]));
    const geo = new THREE.ExtrudeGeometry(sh, { depth: width, bevelEnabled: true, bevelSize: .1, bevelThickness: .1, bevelSegments: 2 });
    geo.translate(0, 0, -width / 2); geo.rotateY(-Math.PI / 2); return mesh(geo, m, body, 0, 0, 0, !ghost);
  }
  const paint = mat(color, o);
  slab([[-2.15, .4], [2.15, .4], [2.25, .9], [1.3, 1.1], [-1.9, 1.15], [-2.2, .9]], 1.7, paint);
  slab([[-1.35, 1.12], [1.05, 1.1], [.35, 1.72], [-.95, 1.74]], 1.5, mat('#1d2a44', o));
  slab([[-.95, 1.73], [.35, 1.71], [.2, 1.85], [-.85, 1.86]], 1.5, paint);
  const wheels = [];
  for (const x of [-.92, .92]) for (const z of [-1.4, 1.4]) {
    const w = new THREE.Group(); w.position.set(x, .45, z); group.add(w);
    mesh(new THREE.CylinderGeometry(.45, .45, .34, 18).rotateZ(Math.PI / 2), mat('#15161c', o), w, 0, 0, 0, !ghost);
    mesh(new THREE.BoxGeometry(.37, .5, .12), mat('#c9ced9', o), w); mesh(new THREE.BoxGeometry(.37, .12, .5), mat('#c9ced9', o), w);
    wheels.push(w);
  }
  const lamps = [];
  for (const x of [-.6, .6]) {
    mesh(new THREE.BoxGeometry(.38, .18, .1), new THREE.MeshBasicMaterial({ color: '#fff6c2', ...o }), body, x, .82, 2.3, false);
    lamps.push(mesh(new THREE.BoxGeometry(.38, .18, .1), new THREE.MeshBasicMaterial({ color: '#7a1420', ...o }), body, x, .9, -2.3, false));
  }
  group.userData = { paint, spin: d => wheels.forEach(w => w.rotation.x = d / .45), brake: on => lamps.forEach(l => l.material.color.set(on ? '#ff2030' : '#7a1420')) };
  return group;
}
function place(obj, path, s, u = 0, bank = 0) {
  const p = path(s), r = rightOf(p.h), f = fwdOf(p.h), rb = r.clone().addScaledVector(UP, Math.tan(bank)).normalize(), n = new V().crossVectors(rb, f).normalize();
  obj.position.set(p.x + r.x * u, (u + HALF) * Math.tan(bank) + .03, p.z + r.z * u);
  obj.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(rb.clone().negate(), n, f));
}

// ---------- graphics ----------
function arrow(color, parent, thick = .14) {
  const o = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color, depthTest: false, transparent: true, fog: false });
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(thick, thick, 1, 12), m), head = new THREE.Mesh(new THREE.ConeGeometry(thick * 2.7, thick * 6, 16), m);
  shaft.renderOrder = head.renderOrder = 10; o.add(shaft, head); parent.add(o);
  o.set = (from, dir, len) => {
    o.visible = len > .05; if (!o.visible) return o;
    const d = dir.clone().normalize(), hl = Math.min(thick * 6, len);
    o.position.copy(from); o.quaternion.setFromUnitVectors(UP, d);
    shaft.scale.y = Math.max(len - hl, .001); shaft.position.y = (len - hl) / 2; head.scale.y = hl / (thick * 6); head.position.y = len - hl / 2;
    o.tip = from.clone().addScaledVector(d, len); return o;
  };
  return o;
}
function screen(p, cam) { const q = p.clone().project(cam); return [(q.x + 1) * W / 2, (1 - q.y) * H / 2]; }
function text(s, x, y, size, color = '#fff', max = 1000) {
  g.font = `${size}px Pop`; const w = g.measureText(s).width; if (w > max) { size *= max / w; g.font = `${size}px Pop`; }
  g.textAlign = 'center'; g.lineJoin = 'round'; g.lineWidth = size * .2; g.strokeStyle = '#14132a'; g.strokeText(s, x, y); g.fillStyle = color; g.fillText(s, x, y);
}
function panel(x, y, w, h, a = .82) { g.fillStyle = `rgba(16,18,44,${a})`; g.beginPath(); g.roundRect(x, y, w, h, 34); g.fill(); g.strokeStyle = 'rgba(255,255,255,.25)'; g.lineWidth = 3; g.stroke(); }
function tag(s, p, cam, color, dx = 0, dy = 0, size = 46) {
  const [x, y] = screen(p, cam); g.font = `${size}px Pop`; const w = g.measureText(s).width + 40;
  const cx = clamp(x + dx, w / 2 + 12, W - w / 2 - 12), cy = y + dy;
  g.strokeStyle = color; g.lineWidth = 4; g.beginPath(); g.moveTo(x, y); g.lineTo(cx, cy); g.stroke();
  panel(cx - w / 2, cy - size * .85, w, size * 1.45, .92); text(s, cx, cy + size * .3, size, color);
}

// ---------- scenes ----------
const make = {};
const offArc = (R, m = 11) => (x, z) => Math.abs(Math.hypot(x - R, z) - R) > m;

function bankedHero(dusk) {
  const R = 80, path = arcPath(R), bank = .24, scene = world({ dusk, clear: offArc(R, 13) });
  road(path, -110, 250, scene, { bank });
  const cars = [['#e8453c', 20, 2.4, 17], ['#ffd23f', 2, -2.5, 15], ['#3fa7ff', 48, -2.5, 15], ['#f4f4f4', -20, 2.4, 17], ['#8e6cf0', 70, 2.4, 17]].map(([c, s, u, v]) => { const m = car(c); scene.add(m); return { m, s, u, v }; });
  return { scene, cars, path, bank, drive: t => cars.forEach(c => { place(c.m, path, c.s + c.v * t, c.u, bank); c.m.userData.spin(c.v * t); }) };
}
make.hook = () => {
  const b = bankedHero(false), cam = new THREE.PerspectiveCamera(52, W / H, .5, 900);
  return { scene: b.scene, cam, update(p, t) {
    b.drive(t); const c = b.cars[0].m.position, e = ease(p);
    const f = fwdOf(b.path(20 + 17 * t).h), r = rightOf(b.path(20 + 17 * t).h);
    cam.position.copy(c).addScaledVector(f, lerp(19, 14, e)).addScaledVector(r, lerp(-9, -5, e)).add(new V(0, lerp(9, 5.5, e), 0));
    cam.lookAt(c.x, c.y + 3, c.z);
  }, hud(p) {
    const k = 1 + .05 * Math.sin(p * 9);
    text('WHY IS THE ROAD', W / 2, 300, 100 * k, '#fff'); text('TILTED?', W / 2, 470, 190 * k, '#ffe14d');
  } };
};
make.straight = () => {
  const R = 38, path = arcPath(R), scene = world({ clear: offArc(R, 10) && ((x, z) => offArc(R, 10)(x, z) && !(Math.abs(x) < 22 && z > 0 && z < 80)) });
  road(path, -60, 160, scene, { rails: false });
  const me = car('#e8453c'), ghost = car('#ffffff', true); scene.add(me, ghost);
  const vel = arrow('#ffe14d', scene, .22), trail = [];
  for (let i = 0; i < 16; i++) trail.push(mesh(new THREE.BoxGeometry(.25, .06, 1.4), new THREE.MeshBasicMaterial({ color: '#ffe14d' }), scene, 0, .1, 0, false));
  const cam = new THREE.PerspectiveCamera(50, W / H, .5, 900), s0 = 4;
  let gp = null;
  return { scene, cam, update(p, t, d) {
    const s = -10 + 17 * t; place(me, path, s, 2.4); me.userData.spin(17 * t);
    const split = (s0 + 10) / 17, q = path(s0), r = rightOf(q.h), f = fwdOf(q.h), from = new V(q.x, 0, q.z).addScaledVector(r, 2.4);
    const dist = Math.max(0, t - split) * 17; ghost.visible = dist > 0; ghost.position.copy(from).addScaledVector(f, dist); ghost.lookAt(ghost.position.clone().add(f));
    trail.forEach((m, i) => { const at = 3 + i * 2.6; m.visible = at < dist; m.position.copy(from).addScaledVector(f, at); m.position.y = .1; m.lookAt(m.position.clone().add(f)); });
    gp = ghost.visible ? ghost.position.clone().add(new V(0, 2.5, 0)) : null;
    vel.set(me.position.clone().add(new V(0, 2.4, 0)), fwdOf(path(s).h), 9);
    cam.position.set(2, 46, -16); cam.lookAt(8, 0, 20);
  }, hud(p) {
    text('YOUR CAR WANTS', W / 2, 260, 88); text('TO GO STRAIGHT', W / 2, 370, 100, '#ffe14d');
    if (gp) tag('NO TURNING FORCE', gp, cam, '#fff', 80, -130);
    tag('VELOCITY', vel.tip, cam, '#ffe14d', -230, -60);
  } };
};
make.grip = () => {
  const R = 55, path = arcPath(R), scene = world({ clear: offArc(R, 11) });
  road(path, -40, 260, scene);
  const me = car('#e8453c'); scene.add(me);
  const force = arrow('#38e8ff', scene, .26), rings = [];
  for (const [x, z] of [[-.95, -1.4], [-.95, 1.4], [.95, -1.4], [.95, 1.4]]) { const o = mesh(new THREE.TorusGeometry(.7, .09, 8, 28).rotateX(Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#38e8ff', depthTest: false, transparent: true }), me, x, .12, z, false); o.renderOrder = 9; rings.push(o); }
  const cam = new THREE.PerspectiveCamera(55, W / H, .5, 900);
  return { scene, cam, update(p, t) {
    const s = 5 + 15 * t; place(me, path, s, 2.4); me.userData.spin(15 * t);
    const r = rightOf(path(s).h), f = fwdOf(path(s).h);
    rings.forEach((o, i) => o.scale.setScalar(1 + .18 * Math.sin(t * 8 + i)));
    force.set(me.position.clone().add(new V(0, 1, 0)), r.clone().negate(), 6.5 * ease(p * 2.5) * (1 + .06 * Math.sin(t * 10)));
    cam.position.copy(me.position).addScaledVector(f, -18).addScaledVector(r, lerp(3.5, 1, ease(p))).add(new V(0, 13, 0));
    cam.lookAt(me.position.clone().addScaledVector(f, 1).addScaledVector(r, -2.5).add(new V(0, -3, 0)));
  }, hud(p) {
    text('FLAT ROAD:', W / 2, 260, 80); text('ONLY GRIP TURNS YOU', W / 2, 370, 92, '#38e8ff');
    if (force.visible) tag('TYRE GRIP', force.tip, cam, '#38e8ff', 0, -190);
    panel(120, 1210, 840, 190); text('GRIP HAS A LIMIT', W / 2, 1275, 48);
    g.fillStyle = '#343a63'; g.fillRect(180, 1315, 720, 44); const v = .25 + .65 * ease((p - .3) * 1.6);
    g.fillStyle = v > .7 ? '#ff5d5d' : '#38e8ff'; g.fillRect(180, 1315, 720 * v, 44); g.fillStyle = '#fff'; g.fillRect(180 + 720 * .92, 1300, 8, 74);
  } };
};

// Rear cross-section rig used by the two banking scenes.
function section(dusk = false) {
  const scene = world({ dusk, clear: (x, z) => Math.abs(x) > 16, trees: 160, spread: 130 });
  const tilt = new THREE.Group(); tilt.position.x = HALF; scene.add(tilt);
  const wedge = mesh(new THREE.BufferGeometry(), mat('#8a6a4a', { side: THREE.DoubleSide }), scene, 0, 0, 0, false); wedge.receiveShadow = false;
  const edge = arrow('#ffe14d', scene, .07), flat = arrow('#ffffff', scene, .07);
  const ramp = a => {
    const w = 2 * HALF, x = HALF - w * Math.cos(a), y = w * Math.sin(a), z = -20;
    wedge.geometry.setAttribute('position', new THREE.Float32BufferAttribute([HALF, 0, z, x, 0, z, x, y, z, x, 0, z, x, 0, 150, x, y, z, x, y, z, x, 0, 150, x, y, 150], 3));
    wedge.geometry.computeVertexNormals(); wedge.visible = a > .005;
    flat.set(new V(HALF, .12, z - .2), new V(-1, 0, 0), w); edge.set(new V(HALF, .12, z - .2), new V(-Math.cos(a), Math.sin(a), 0), w);
  };
  const inner = new THREE.Group(); inner.position.x = -HALF; tilt.add(inner);
  // the deck pivots about its low inner edge at world x = +HALF
  const deck = mesh(new THREE.BoxGeometry(HALF * 2, .7, 170), mat('#3b3f4a'), inner, 0, -.36, 65);
  for (const x of [-HALF + .4, HALF - .4]) mesh(new THREE.BoxGeometry(.18, .04, 170), mat('#f4f4f4'), inner, x, .01, 65, false);
  const dashes = []; for (let i = 0; i < 20; i++) dashes.push(mesh(new THREE.BoxGeometry(.2, .04, 3.5), mat('#ffd23f'), inner, -2.8, .02, 0, false));
  const me = car('#e8453c'); inner.add(me);
  // screen right is world -x when looking along +z, so the slab rises toward -x
  const set = (a, t) => {
    tilt.rotation.z = -a; ramp(a);
    dashes.forEach((d, i) => d.position.z = ((i * 8 - t * 22) % 160 + 160) % 160 - 18);
    me.userData.spin(t * 22); scene.updateMatrixWorld();
    return { c: me.localToWorld(new V(0, 1.1, 0)), n: new V(Math.sin(-a) * 1, Math.cos(a), 0) };
  };
  return { scene, set };
}
make.bank = () => {
  const s = section(), cam = new THREE.PerspectiveCamera(50, W / H, .5, 900);
  const N = arrow('#4dff88', s.scene, .2), Ny = arrow('#ffffff', s.scene, .11), Nx = arrow('#38e8ff', s.scene, .2), mg = arrow('#ff9d2e', s.scene, .2);
  let a = 0, c;
  return { scene: s.scene, cam, update(p, t) {
    a = .26 * ease((p - .08) * 2.4); const o = s.set(a, t); c = o.c;
    // surface normal, leaning toward the inside (screen left = world +x)
    const n = new V(Math.sin(a), Math.cos(a), 0);
    const up = c.clone().add(new V(0, 0, -.2)), k = ease((p - .35) * 3), len = 4.8;
    N.set(up, n, len * ease(p * 4)); mg.set(up, new V(0, -1, 0), len * Math.cos(a) * ease(p * 4) * .5);
    Ny.set(up, UP, len * Math.cos(a) * k); Nx.set(up.clone().addScaledVector(UP, len * Math.cos(a)), new V(1, 0, 0), len * Math.sin(a) * ease((p - .55) * 4));
    cam.position.set(lerp(-4, 0, ease(p)), 6.5, -31); cam.lookAt(0, 1.6, -8);
  }, hud(p) {
    text('SO THEY BANK IT', W / 2, 270, 104, '#ffe14d'); text(`TILT ${(a * 180 / Math.PI).toFixed(0)}°`, W / 2, 380, 72);
    if (N.visible) tag('ROAD PUSHES', N.position.clone().lerp(N.tip, .6), cam, '#4dff88', -300, 0);
    if (mg.visible) tag('YOUR WEIGHT', mg.tip, cam, '#ff9d2e', 300, 0);
    if (Nx.visible) tag('INWARD PUSH', Nx.tip, cam, '#38e8ff', 250, -20);
    if (a > .1) { const [x, y] = screen(new V(3, .55, -20.2), cam); text('θ', x, y + 14, 64, '#ffe14d'); }
    text('tilt drawn bigger than real', W / 2, 1420, 36, '#fff');
  } };
};
make.speed = () => {
  const s = section(true), cam = new THREE.PerspectiveCamera(50, W / H, .5, 900), a = 14 * Math.PI / 180;
  const N = arrow('#4dff88', s.scene, .2), Nx = arrow('#38e8ff', s.scene, .24);
  return { scene: s.scene, cam, update(p, t) {
    const { c } = s.set(a, t), n = new V(Math.sin(a), Math.cos(a), 0);
    N.set(c, n, 4.5); Nx.set(c, new V(1, 0, 0), 3.4);
    const q = ease(p); cam.position.set(lerp(7, -5, q), 6.5, -31); cam.lookAt(0, 2.8, -8);
  }, hud(p) {
    text('THE MAGIC SPEED', W / 2, 250, 100, '#ffe14d');
    panel(90, 310, 900, 300); text('tan θ = v² ÷ (r × g)', W / 2, 420, 84);
    text('v speed   r curve radius   g gravity', W / 2, 495, 38, '#aeb6e8');
    text('80 km/h on a 200 m curve: θ ≈ 14°', W / 2, 570, 46, '#4dff88');
    if (p > .45) { panel(170, 1260, 740, 160); text('SIDEWAYS GRIP NEEDED', W / 2, 1320, 46); text('ZERO', W / 2, 1400, 80, '#38e8ff'); }
    text('real roads tilt less, tyres do the rest', W / 2, 1460, 34);
  } };
};

// straight -> clothoid (curvature rising linearly) -> circular arc
const L0 = 45, LS = 60, RR = 32;
const curv = s => clamp((s - L0) / LS) / RR;
const table = (() => { const t = []; let x = 0, z = -40, h = 0; for (let i = 0; i <= 2000; i++) { const s = -40 + i * .1; t.push({ x, z, h }); h += curv(s) * .1; x += Math.sin(h) * .1; z += Math.cos(h) * .1; } return t; })();
const spiralPath = s => table[clamp(Math.round((s + 40) * 10), 0, 2000)];
make.spiral = () => {
  const near = (x, z) => { for (let i = 0; i <= 1600; i += 25) if (Math.hypot(x - table[i].x, z - table[i].z) < 11) return false; return true; };
  const scene = world({ clear: near });
  road(spiralPath, -40, 120, scene, { rails: false });
  ribbon(spiralPath, L0, L0 + LS, 40, [-HALF + .8, HALF - .9], () => .06, mat('#38e8ff', { transparent: true, opacity: .45 }), scene);
  const me = car('#ffd23f'); scene.add(me);
  const cam = new THREE.PerspectiveCamera(50, W / H, .5, 900);
  let s = 0, lead = new V();
  return { scene, cam, update(p, t) {
    s = 42 + 72 * p; place(me, spiralPath, s, 0); me.userData.spin(s);
    const a = spiralPath(62), m = me.position;
    cam.position.set(m.x * .5 - 8, 42, m.z * .5 - 4); cam.lookAt(lerp(a.x, m.x, .6), 0, lerp(a.z, m.z, .6) + 3);
  }, hud(p, t) {
    text('CURVES START GENTLY', W / 2, 250, 90); text('SPIRAL = CLOTHOID', W / 2, 350, 72, '#38e8ff');
    panel(60, 1080, 960, 350);
    // steering wheel follows curvature
    g.save(); g.translate(230, 1250); g.rotate(-curv(s) * RR * 2.1); g.strokeStyle = '#fff'; g.lineWidth = 24; g.beginPath(); g.arc(0, 0, 112, 0, 7); g.stroke();
    g.lineWidth = 18; for (const a of [0, Math.PI, Math.PI / 2]) { g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a) * 112, Math.sin(a) * 112); g.stroke(); }
    g.fillStyle = '#ffd23f'; g.fillRect(-12, -128, 24, 34); g.restore();
    const x0 = 430, x1 = 970, y0 = 1350, y1 = 1180, X = v => lerp(x0, x1, (v - 20) / 95), Y = k => lerp(y0, y1, k * RR);
    text('SHARPNESS OF CURVE', 700, 1140, 36, '#aeb6e8');
    g.strokeStyle = '#6a719e'; g.lineWidth = 4; g.beginPath(); g.moveTo(x0, y1 - 20); g.lineTo(x0, y0); g.lineTo(x1, y0); g.stroke();
    g.setLineDash([16, 12]); g.strokeStyle = '#ff5d5d'; g.lineWidth = 7; g.beginPath(); g.moveTo(x0, y0); g.lineTo(X(75), y0); g.lineTo(X(75), y1); g.lineTo(x1, y1); g.stroke(); g.setLineDash([]);
    g.strokeStyle = '#38e8ff'; g.lineWidth = 10; g.beginPath(); for (let v = 20; v <= s; v += 1) g.lineTo(X(v), Y(curv(v))); g.stroke();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(X(s), Y(curv(s)), 16, 0, 7); g.fill();
    text('sudden', 610, 1210, 32, '#ff5d5d'); text('spiral', 880, 1300, 32, '#38e8ff'); text('distance →', 700, 1405, 32, '#aeb6e8');
  } };
};
make.crown = () => {
  const scene = world({ clear: (x, z) => Math.abs(x) > 15, ground: '#4d8a3a', trees: 160, spread: 130 });
  const slope = .13, top = 1.5, yAt = x => top - Math.abs(x) * slope, HW = 8;
  const sh = new THREE.Shape(); sh.moveTo(-HW, -.2); sh.lineTo(HW, -.2); sh.lineTo(HW, yAt(HW)); sh.lineTo(0, top); sh.lineTo(-HW, yAt(HW)); sh.closePath();
  mesh(new THREE.ExtrudeGeometry(sh, { depth: 160, bevelEnabled: false }), mat('#3b3f4a'), scene, 0, 0, -6);
  const stripe = (x, len, z, c) => { const m = mesh(new THREE.BoxGeometry(.2, .05, len), mat(c), scene, x, yAt(x) + .03, z, false); m.rotation.z = -Math.sign(x) * Math.atan(slope); return m; };
  for (const x of [-HW + .5, HW - .5]) stripe(x, 160, 74, '#f4f4f4');
  for (const x of [-.22, .22]) stripe(x, 160, 74, '#ffd23f');
  for (const x of [-HW - .9, HW + .9]) mesh(new THREE.BoxGeometry(1.6, .1, 160), mat('#3a9bd9'), scene, x, -.05, 74, false);
  for (const d of [-1, 1]) arrow('#ffe14d', scene, .1).set(new V(0, top + .08, -6.1), new V(d, -slope, 0), HW * Math.hypot(1, slope));
  const me = car('#8e6cf0'); scene.add(me); me.position.set(-3.6, yAt(3.6), 9); me.rotation.set(0, 0, Math.atan(slope));
  const r = rand(5), N = 420, drop = new THREE.InstancedMesh(new THREE.SphereGeometry(.065, 6, 6), new THREE.MeshBasicMaterial({ color: '#bfe6ff' }), N); scene.add(drop); drop.frustumCulled = false;
  const seeds = [...Array(N)].map(() => ({ x: (r() - .5) * HW * 1.8, z: r() * 45 - 6, ph: r() }));
  const flows = [-1, 1].map(() => arrow('#38e8ff', scene, .2)), M = new THREE.Matrix4();
  const cam = new THREE.PerspectiveCamera(52, W / H, .5, 900);
  return { scene, cam, update(p, t) {
    seeds.forEach((s, i) => {
      const u = (s.ph + t * .7) % 1; let x = s.x, y, sy = 1;
      if (u < .45) { y = yAt(x) + (1 - u / .45) * 9; sy = 6; }
      else { const k = (u - .45) / .55, side = Math.sign(s.x) || 1; x = side * lerp(Math.abs(s.x), HW + .4, k * k); y = yAt(x) + .1; }
      M.makeScale(1, sy, 1).setPosition(x, y, s.z); drop.setMatrixAt(i, M);
    });
    drop.instanceMatrix.needsUpdate = true;
    flows.forEach((a, i) => { const side = i ? 1 : -1; a.set(new V(side * 1, top + .7, 2), new V(side, -slope, 0), 6 * ease((p - .25) * 2)); });
    cam.position.set(0, lerp(9, 7, ease(p)), lerp(-27, -24, ease(p))); cam.lookAt(0, .5, 4);
  }, hud(p) {
    text('RAIN? THE ROAD', W / 2, 260, 96); text('HAS A CROWN', W / 2, 380, 112, '#38e8ff');
    tag('HIGH MIDDLE', new V(0, top, 2), cam, '#ffe14d', 0, -250);
    if (p > .35) { panel(150, 1250, 780, 150); text('water runs off the sides', W / 2, 1345, 52); }
    text('slope drawn much bigger than real', W / 2, 1460, 36);
  } };
};
make.brake = () => {
  const scene = world({ clear: (x, z) => Math.abs(x) > 14, trees: 200, spread: 160 });
  road(linePath, -60, 220, scene, { rails: false });
  // braking only, friction coefficient 0.7 (dry road): d = v^2 / (2 * 0.7 * 9.81)
  const A = .7 * 9.81, lanes = [{ v: 50 / 3.6, u: 2.8, c: '#3fa7ff', hex: '#3fa7ff', kmh: 50 }, { v: 100 / 3.6, u: -2.8, c: '#e8453c', hex: '#ff6b5d', kmh: 100 }];
  lanes.forEach(l => {
    l.m = car(l.c); scene.add(l.m); l.d = l.v * l.v / (2 * A);
    l.strip = mesh(new THREE.BoxGeometry(4.6, .04, 1), new THREE.MeshBasicMaterial({ color: l.c, transparent: true, opacity: .55 }), scene, 0, .06, 0, false);
  });
  mesh(new THREE.BoxGeometry(11.2, .06, .7), new THREE.MeshBasicMaterial({ color: '#fff' }), scene, 0, .09, 0, false);
  const cam = new THREE.PerspectiveCamera(52, W / H, .5, 900);
  return { scene, cam, update(p, t, d) {
    // simulation clock: brakes hit at 15% of the scene, the fast car stops at 75%
    const stop = lanes[1].v / A, sim = (p - .15) / .6 * stop;
    lanes.forEach(l => {
      const T = l.v / A, z = sim < 0 ? l.v * sim : (sim < T ? l.v * sim - A * sim * sim / 2 : l.d);
      l.z = z; l.m.position.set(-l.u, .03, z); l.m.userData.spin(z); l.m.userData.brake(sim >= 0);
      const len = Math.max(.01, z); l.strip.scale.z = len; l.strip.position.set(-l.u, .06, len / 2);
    });
    cam.position.set(lerp(-4, 0, ease(p)), 30, -33); cam.lookAt(0, 0, 21);
  }, hud(p) {
    text('DOUBLE THE SPEED', W / 2, 250, 96); if (p > .5) text('4× THE DISTANCE', W / 2, 370, 108, '#ffe14d');
    lanes.forEach((l, i) => tag(`${l.kmh} km/h: ${Math.round(clamp(l.z, 0, l.d))} m`, new V(-l.u, 2.2, l.z), cam, l.hex, i ? 190 : -190, i ? -110 : -150, 48));
    text('braking only, dry road example', W / 2, 1450, 38);
  } };
};
make.jam = () => {
  const R = 36.6, scene = world({ clear: (x, z) => Math.abs(Math.hypot(x, z) - R) > 11, trees: 110, spread: 120 });
  const ring = s => ({ x: R * Math.cos(s / R), z: -R * Math.sin(s / R), h: s / R + Math.PI });
  road(ring, 0, 2 * Math.PI * R + .1, scene, { rails: false, dash: false });
  const cars = [...Array(22)].map(() => { const m = car('#4dff88'); m.scale.setScalar(1.15); scene.add(m); return m; });
  const mark = mesh(new THREE.TorusGeometry(R, .8, 8, 40, .9), new THREE.MeshBasicMaterial({ color: '#ff3b3b', transparent: true, opacity: .75 }), scene, 0, .2, 0, false);
  mark.rotation.order = 'YXZ'; mark.rotation.x = -Math.PI / 2;
  const cam = new THREE.PerspectiveCamera(52, W / H, .5, 900), col = new THREE.Color();
  const om = .42, ow = .32; let jp = new V(), amp = 0;
  return { scene, cam, update(p, t) {
    amp = .56 * ease((p - .08) * 2.4);
    cars.forEach((m, i) => {
      const u = i / 22 * 2 * Math.PI + (om + ow) * t, th = u - ow * t - amp * Math.sin(u), v = (om + ow) * (1 - amp * Math.cos(u)) - ow;
      place(m, ring, th * R, 1.6); m.userData.spin(th * R);
      const k = clamp((v - .03) / (om - .03)); col.set('#ff3b3b').lerp(new THREE.Color('#4dff88'), k); m.userData.paint.color.copy(col); m.userData.brake(k < .5);
    });
    const th = -ow * t; mark.rotation.y = th - .45; mark.visible = amp > .25; jp.set(R * Math.cos(th), 2, -R * Math.sin(th));
    cam.position.set(0, 126, 82); cam.lookAt(0, 0, 14);
  }, hud(p) {
    text('ONE BRAKE TAP...', W / 2, 250, 92); if (p > .3) text('PHANTOM JAM', W / 2, 370, 120, '#ff6b5d');
    if (mark.visible) tag('JAM MOVES BACKWARDS', jp, cam, '#ff6b5d', 0, -150, 40);
    panel(60, 1385, 960, 90); text('cars drive ↺', 300, 1447, 46, '#4dff88'); text('jam travels ↻', 770, 1447, 46, '#ff6b5d');
  } };
};
make.end = () => {
  const b = bankedHero(true), cam = new THREE.PerspectiveCamera(52, W / H, .5, 900);
  return { scene: b.scene, cam, update(p, t) {
    b.drive(t); const c = b.cars[0].m.position, q = b.path(20 + 17 * t), f = fwdOf(q.h), r = rightOf(q.h), e = ease(1 - p);
    cam.position.copy(c).addScaledVector(f, lerp(19, 24, 1 - e)).addScaledVector(r, lerp(-9, -13, 1 - e)).add(new V(0, lerp(9, 13, 1 - e), 0));
    cam.lookAt(c.x, c.y + 3, c.z);
  }, hud() { text('THE SECRET', W / 2, 300, 110); text('TILT', W / 2, 500, 230, '#ffe14d'); text('follow for more', W / 2, 1440, 52); } };
};

// ---------- captions and driver ----------
function captions(line, t, sp) {
  const chunks = []; let cur = [];
  for (const w of line.split(' ')) { cur.push(w); if (cur.length === 3 || '.,?!'.includes(w.slice(-1)) || cur.join(' ').length > 13) { chunks.push(cur); cur = []; } }
  if (cur.length) chunks.push(cur);
  const wt = chunks.map(c => c.reduce((s, w) => s + w.length + 1 + ('.?!'.includes(w.slice(-1)) ? 6 : w.endsWith(',') ? 3 : 0), 0));
  const total = wt.reduce((a, b) => a + b); let acc = 0;
  for (let i = 0; i < chunks.length; i++) {
    const start = acc / total * sp; acc += wt[i];
    if (t < acc / total * sp || i === chunks.length - 1) { text(chunks[i].join(' ').toUpperCase(), W / 2, 1590, 90 * Math.min(1, .8 + (t - start) * 2.5), '#fff', 940); return; }
  }
}
let SC, built = {};
window.init = async scenes => { SC = scenes; const f = new FontFace('Pop', 'url(/Poppins-Bold.ttf)'); await f.load(); document.fonts.add(f); };
window.renderFrame = (k, i) => {
  const sc = SC[k], b = built[sc.name] ||= make[sc.name](), d = sc.n / FPS, t = i / FPS, p = i / sc.n;
  b.update(p, t, d); renderer.render(b.scene, b.cam); g.drawImage(renderer.domElement, 0, 0);
  b.cam.updateMatrixWorld(); b.hud(p, t); captions(sc.cap, t, sc.sp);
  return out.toDataURL('image/jpeg', .92).slice(23);
};
window.ready = true;
