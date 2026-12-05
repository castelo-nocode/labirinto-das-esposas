// Gera o labirinto (igual para os dois times) com magos, pedras, flores e saída.
(function () {
  const T = { FLOOR: 0, FLOOR2: 1, WALL: 2, FLOWERS: 3, ROCK: 4, EXIT: 5, EXIT_OPEN: 6, START: 7, RUBBLE: 8 };

  function rng(seed) {
    let s = seed >>> 0 || 1;
    return () => {
      s = (s + 0x6d2b79f5) >>> 0;
      let t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  const DIRS = [[0, -1], [1, 0], [0, 1], [-1, 0]];

  function bfs(tiles, w, h, sx, sy, passable) {
    const dist = new Array(w * h).fill(-1);
    const prev = new Array(w * h).fill(-1);
    const q = [sy * w + sx];
    dist[q[0]] = 0;
    for (let i = 0; i < q.length; i++) {
      const c = q[i], x = c % w, y = (c / w) | 0;
      for (const [dx, dy] of DIRS) {
        const nx = x + dx, ny = y + dy, n = ny * w + nx;
        if (nx < 0 || ny < 0 || nx >= w || ny >= h || dist[n] >= 0) continue;
        if (!passable(tiles[ny][nx], nx, ny)) continue;
        dist[n] = dist[c] + 1;
        prev[n] = c;
        q.push(n);
      }
    }
    return { dist, prev };
  }

  function generate(cells, seed, wizardsCfg, groomsCfg) {
    groomsCfg = groomsCfg || [];
    const r = rng(seed);
    const pick = (arr) => arr[Math.floor(r() * arr.length)];
    const w = cells * 2 + 1, h = w;
    const tiles = [];
    for (let y = 0; y < h; y++) tiles.push(new Array(w).fill(T.WALL));

    // labirinto perfeito (busca em profundidade)
    const seen = new Set();
    const stack = [[0, 0]];
    seen.add('0,0');
    tiles[1][1] = T.FLOOR;
    while (stack.length) {
      const [cx, cy] = stack[stack.length - 1];
      const opts = DIRS.filter(([dx, dy]) => {
        const nx = cx + dx, ny = cy + dy;
        return nx >= 0 && ny >= 0 && nx < cells && ny < cells && !seen.has(nx + ',' + ny);
      });
      if (!opts.length) { stack.pop(); continue; }
      const [dx, dy] = pick(opts);
      const nx = cx + dx, ny = cy + dy;
      tiles[cy * 2 + 1 + dy][cx * 2 + 1 + dx] = T.FLOOR;
      tiles[ny * 2 + 1][nx * 2 + 1] = T.FLOOR;
      seen.add(nx + ',' + ny);
      stack.push([nx, ny]);
    }

    const isFloor = (t) => t !== T.WALL;
    const start = { x: 1, y: 1 };
    const d0 = bfs(tiles, w, h, start.x, start.y, isFloor);
    // saída = sala mais distante da entrada
    let exit = null, best = -1;
    for (let cy = 0; cy < cells; cy++) for (let cx = 0; cx < cells; cx++) {
      const x = cx * 2 + 1, y = cy * 2 + 1, d = d0.dist[y * w + x];
      if (d > best) { best = d; exit = { x, y }; }
    }
    // caminho certo até a saída
    const path = [];
    for (let c = exit.y * w + exit.x; c >= 0; c = d0.prev[c]) path.unshift({ x: c % w, y: (c / w) | 0 });

    // noivos ficam no caminho certo, espalhados do começo ao fim (sempre numa "sala")
    const centers = path.map((p, i) => ({ ...p, i })).filter((p) => p.x % 2 === 1 && p.y % 2 === 1);
    const grooms = [];
    const n = groomsCfg.length;
    groomsCfg.forEach((cfg, k) => {
      const frac = n === 1 ? 0.5 : 0.14 + (0.8 * k) / (n - 1);
      let target = Math.round(path.length * frac);
      target = Math.min(Math.max(target, 6), path.length - 3);
      let best = null;
      for (const c of centers) {
        if (grooms.some((g) => Math.abs(g.i - c.i) < 4) || c.i < 5 || c.i > path.length - 3) continue;
        if (!best || Math.abs(c.i - target) < Math.abs(best.i - target)) best = c;
      }
      if (!best) return;
      const prev = path[best.i - 1];
      const facing = prev.y < best.y ? 'up' : prev.y > best.y ? 'down' : prev.x < best.x ? 'left' : 'right';
      grooms.push({ x: best.x, y: best.y, i: best.i, facing, idx: k });
    });
    grooms.sort((a, b) => a.i - b.i);

    // pedra que bloqueia o caminho (precisa da picareta)
    let gate = null;
    const pickGroom = grooms.find((g) => groomsCfg[g.idx].premio === 'picareta');
    const pickWizardCfg = wizardsCfg.some((w) => w.recompensa === 'picareta');
    let gi = -1;
    if (pickGroom) {
      const next = grooms.find((g) => g.i > pickGroom.i);
      gi = Math.floor((pickGroom.i + (next ? next.i : path.length - 1)) / 2);
    } else if (pickWizardCfg) gi = Math.floor(path.length * 0.55);
    if (gi > 0) {
      while (gi < path.length - 2 && path[gi].x % 2 === 1 && path[gi].y % 2 === 1) gi++; // num corredor, não numa sala
      gate = path[gi];
      tiles[gate.y][gate.x] = T.ROCK;
    }
    const onPath = new Set(path.map((p) => p.x + ',' + p.y));

    const noRock = (t) => isFloor(t) && t !== T.ROCK;
    const regionA = bfs(tiles, w, h, start.x, start.y, noRock).dist;

    // becos sem saída (lugar dos magos)
    const deadEnds = [];
    for (let cy = 0; cy < cells; cy++) for (let cx = 0; cx < cells; cx++) {
      const x = cx * 2 + 1, y = cy * 2 + 1;
      if ((x === start.x && y === start.y) || (x === exit.x && y === exit.y)) continue;
      const open = DIRS.filter(([dx, dy]) => isFloor(tiles[y + dy][x + dx]));
      if (open.length === 1) deadEnds.push({ x, y, open: open[0], dist: d0.dist[y * w + x], inA: regionA[y * w + x] >= 0 });
    }

    const wizards = [];
    const used = new Set();
    const farEnough = (c) => wizards.every((m) => Math.abs(m.x - c.x) + Math.abs(m.y - c.y) >= 6);
    let torchCount = 0;
    wizardsCfg.forEach((cfg, idx) => {
      let wantA = true, prefer = 'near';
      if (cfg.recompensa === 'picareta') prefer = 'far';
      if (cfg.recompensa === 'tocha') { wantA = torchCount === 0; torchCount++; }
      let cands = deadEnds.filter((c) => !used.has(c.x + ',' + c.y) && c.inA === wantA && c.dist > 6);
      if (!cands.length) cands = deadEnds.filter((c) => !used.has(c.x + ',' + c.y) && (c.inA || cfg.recompensa !== 'picareta'));
      if (!cands.length) return;
      const spaced = cands.filter(farEnough);
      if (spaced.length) cands = spaced;
      cands.sort((a, b) => a.dist - b.dist);
      const half = Math.max(1, Math.ceil(cands.length / 2));
      const pool = prefer === 'far' ? cands.slice(cands.length - half) : cands.slice(0, half);
      const c = pick(pool);
      used.add(c.x + ',' + c.y);
      const facing = c.open[1] < 0 ? 'up' : c.open[1] > 0 ? 'down' : c.open[0] < 0 ? 'left' : 'right';
      wizards.push({ x: c.x, y: c.y, facing, idx, ...cfg });
    });
    const wizardAt = new Set(wizards.map((m) => m.x + ',' + m.y).concat(grooms.map((g) => g.x + ',' + g.y)));

    // pedras extras em corredores laterais (sem prender o mago da picareta)
    const corridors = [];
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      if (tiles[y][x] !== T.FLOOR || onPath.has(x + ',' + y) || (x % 2 === 1 && y % 2 === 1)) continue;
      if (Math.abs(x - start.x) + Math.abs(y - start.y) < 5) continue;
      if (DIRS.some(([dx, dy]) => wizardAt.has(x + dx + ',' + (y + dy)))) continue;
      corridors.push({ x, y });
    }
    const pickWiz = wizards.find((m) => m.recompensa === 'picareta');
    const extra = Math.max(2, Math.round(cells / 3));
    for (let i = 0, tries = 0; i < extra && tries < 200; tries++) {
      const c = pick(corridors);
      if (tiles[c.y][c.x] !== T.FLOOR) continue;
      tiles[c.y][c.x] = T.ROCK;
      if (pickWiz) {
        const reach = bfs(tiles, w, h, start.x, start.y, noRock).dist;
        if (reach[pickWiz.y * w + pickWiz.x] < 0) { tiles[c.y][c.x] = T.FLOOR; continue; }
      }
      i++;
    }

    // canteiros de flores (onde aparecem os noivos)
    const floorTiles = [];
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      if (tiles[y][x] !== T.FLOOR || wizardAt.has(x + ',' + y)) continue;
      if (Math.abs(x - start.x) + Math.abs(y - start.y) < 4) continue;
      if (Math.abs(x - exit.x) + Math.abs(y - exit.y) < 2) continue;
      floorTiles.push({ x, y });
    }
    const patches = Math.round(cells * cells * 0.16);
    for (let i = 0; i < patches; i++) {
      let c = pick(floorTiles);
      const len = 2 + Math.floor(r() * 3);
      for (let k = 0; k < len && c; k++) {
        if (tiles[c.y][c.x] === T.FLOOR && !wizardAt.has(c.x + ',' + c.y)) tiles[c.y][c.x] = T.FLOWERS;
        const nexts = DIRS.map(([dx, dy]) => ({ x: c.x + dx, y: c.y + dy }))
          .filter((n) => tiles[n.y][n.x] === T.FLOOR && !wizardAt.has(n.x + ',' + n.y) &&
            Math.abs(n.x - start.x) + Math.abs(n.y - start.y) >= 4);
        c = nexts.length ? pick(nexts) : null;
      }
    }

    // variação no chão
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (tiles[y][x] === T.FLOOR && r() < 0.3) tiles[y][x] = T.FLOOR2;
    tiles[start.y][start.x] = T.START;
    tiles[exit.y][exit.x] = T.EXIT;

    return { w, h, tiles, start, exit, wizards, grooms, gate, pathLength: path.length };
  }

  window.Maze = { T, generate };
})();
