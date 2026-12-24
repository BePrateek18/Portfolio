(function(){
  var P = window.PROJECTS;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var esc = function(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
  // k = 0 is the company's logo tile, k >= 1 are its images
  function count(p){ return p.brand ? p.images.length + 1 : 2; }
  function visual(p, k){
    var br = p.brand;
    if (br && k === 0) return '<div class="mark' + (br.full ? ' full' : '') + (br.invert ? ' invert' : '') + '" style="background:' + br.bg + '"><img src="assets/brand/' + br.logo + '" alt="" draggable="false"></div>';
    if (br && p.images[k - 1]) return '<img src="assets/work/' + p.images[k - 1][0] + '" alt="" draggable="false">';
    return '<div class="poster' + (k % 2 ? ' alt' : '') + '"><span>' + esc(k % 2 ? p.stats[0][0] : p.name) + '</span></div>';
  }
  function ratioOf(p, k){ if (p.brand && k === 0) return 1.25; var m = p.brand && p.images[k - 1]; return m ? m[1] : .75; }
  var url = function(p){ return 'projects/' + p.slug + '.html'; };

  // ---- hero: small project images writing the initials "PB" ----------------
  var PATHS = [
    'M5,335 C90,268 210,310 330,285',
    'M330,285 C400,250 450,60 505,42 C545,50 490,170 455,255 C425,335 385,430 365,450',
    'M395,140 C450,60 620,45 625,135 C620,225 520,260 445,240',
    'M815,85 C790,180 755,310 720,415',
    'M765,120 C860,40 1000,65 965,150 C940,205 860,225 800,232 C910,210 1005,250 960,330 C910,400 805,415 722,398',
    'M722,398 C820,340 1010,265 1252,270'
  ];

  var sig = document.getElementById('sig'), pool = [];
  P.forEach(function(p){ for (var k = 0; k < count(p); k++) pool.push([p, k]); if (p.brand) pool.push([p, 0]); });
  var seed = 7, rnd = function(){ seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  var ns = 'http://www.w3.org/2000/svg', svg = document.createElementNS(ns, 'svg'), n = 0, bits = [];
  svg.setAttribute('width', 0); svg.setAttribute('height', 0); svg.style.position = 'absolute'; document.body.appendChild(svg);
  PATHS.forEach(function(d){
    var path = document.createElementNS(ns, 'path'); path.setAttribute('d', d); svg.appendChild(path);
    var len = path.getTotalLength();
    for (var s = 0; s < len; ) {
      var pt = path.getPointAtLength(s);
      var edge = Math.min(1, Math.min(pt.x, 1257 - pt.x) / 420);       // smaller toward the tails
      var size = (8 + 21 * edge) * (0.75 + rnd() * 0.55);
      var item = pool[(n * 7) % pool.length], a = document.createElement('a');
      a.href = url(item[0]); a.tabIndex = -1; a.setAttribute('aria-label', item[0].name);
      var x = pt.x + (rnd() - .5) * 9, y = pt.y + (rnd() - .5) * 9;
      a.style.cssText = 'left:' + (x / 12.57) + '%;top:' + (y / 4.8) + '%;width:' + (size / 12.57) + '%;aspect-ratio:' + [1, 1.33, .8][n % 3] +
        ';--r:' + ((rnd() - .5) * 26).toFixed(1) + 'deg;--d:' + (n * 6) + 'ms;z-index:' + Math.round(rnd() * 40);
      a.innerHTML = visual(item[0], item[1]);
      sig.appendChild(a); bits.push({ el: a, x: x / 1257, y: y / 480 });
      s += size * 0.46; n++;
    }
  });
  svg.remove();
  var hero = document.getElementById('home');
  if (!reduce) {
    hero.addEventListener('pointermove', function(e){
      var r = sig.getBoundingClientRect();
      bits.forEach(function(b){
        var dx = r.left + b.x * r.width - e.clientX, dy = r.top + b.y * r.height - e.clientY, d = Math.hypot(dx, dy) || 1;
        var f = d < 110 ? (110 - d) / 110 * 34 : 0;
        b.el.style.setProperty('--dx', (dx / d * f).toFixed(1) + 'px'); b.el.style.setProperty('--dy', (dy / d * f).toFixed(1) + 'px');
      });
    });
    hero.addEventListener('pointerleave', function(){ bits.forEach(function(b){ b.el.style.setProperty('--dx', '0px'); b.el.style.setProperty('--dy', '0px'); }); });
  }

  // ---- selected works: floating sphere --------------------------------------
  var globe = document.getElementById('globe'), works = document.getElementById('works');
  var list = [];
  for (var k = 0; k < 3; k++) P.forEach(function(p){ if (k < Math.min(3, count(p))) list.push([p, k]); });
  var N = list.length, GA = Math.PI * (3 - Math.sqrt(5)), tiles = [];
  list.forEach(function(it, i){
    var p = it[0], ratio = Math.max(.7, Math.min(1.5, ratioOf(p, it[1])));
    var w = ratio > 1 ? 112 : 86, a = document.createElement('a');
    a.className = 'tile'; a.href = url(p); a.setAttribute('aria-label', p.name + ' project'); if (it[1]) a.tabIndex = -1;
    a.innerHTML = visual(p, it[1]);
    var yy = 1 - 2 * (i + .5) / N, rr = Math.sqrt(1 - yy * yy);
    globe.appendChild(a);
    tiles.push({ el: a, p: p, w: w, h: w / ratio, x: rr * Math.cos(i * GA), y: yy, z: rr * Math.sin(i * GA) });
  });

  var theta = 0, tiltX = -.12, vel = 0, hover = null, drag = false, moved = 0, lx = 0, ly = 0, R = 260, S = 1, open = false, visible = false, shown = null;
  function fit(){
    var w = globe.clientWidth || innerWidth, h = globe.clientHeight || innerHeight;
    R = Math.min(w * .36, h * .36); S = Math.max(.6, R / 270);
    tiles.forEach(function(t){
      t.el.style.width = (t.w * S) + 'px'; t.el.style.height = (t.h * S) + 'px';
      t.el.style.margin = (-t.h * S / 2) + 'px 0 0 ' + (-t.w * S / 2) + 'px';
    });
  }
  addEventListener('resize', fit); fit();
  function caption(t){
    if (t.p === shown) return; shown = t.p;
    document.getElementById('capK').textContent = t.p.name + (t.p.slug === 'alumable' ? ' (formerly Alumly)' : '') + ' — ' + t.p.duration;
    document.getElementById('capT').textContent = t.p.short;
  }
  var last = performance.now();
  function frame(now){
    var dt = Math.min(48, now - last) / 16.667; last = now;
    if (visible && !open) {
      if (!drag) { vel *= Math.pow(.94, dt); theta += ((hover || reduce ? 0 : .0032) + vel) * dt; }
      var c = Math.cos(theta), s = Math.sin(theta), cx = Math.cos(tiltX), sx = Math.sin(tiltX), front = null, best = -9;
      tiles.forEach(function(t){
        var x = t.x * c + t.z * s, z = -t.x * s + t.z * c, y = t.y * cx - z * sx, zz = t.y * sx + z * cx, d = (zz + 1) / 2;
        var sc = .42 + .78 * d * d + (hover === t ? .18 : 0);
        t.el.style.transform = 'translate3d(' + (x * R).toFixed(1) + 'px,' + (y * R).toFixed(1) + 'px,0) scale(' + sc.toFixed(3) + ')';
        t.el.style.opacity = (hover === t ? 1 : .35 + .65 * d).toFixed(2);
        t.el.style.zIndex = hover === t ? 200 : Math.round(d * 100);
        if (zz > best) { best = zz; front = t; }
      });
      caption(hover || front);
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  globe.addEventListener('pointerdown', function(e){ drag = true; moved = 0; vel = 0; lx = e.clientX; ly = e.clientY; });
  addEventListener('pointermove', function(e){
    if (!drag) return;
    var dx = e.clientX - lx, dy = e.clientY - ly; lx = e.clientX; ly = e.clientY;
    moved += Math.abs(dx) + Math.abs(dy);
    if (moved > 6) globe.classList.add('drag');
    theta += dx * .006; vel = dx * .006; tiltX = Math.max(-1, Math.min(1, tiltX - dy * .004));
  });
  function up(){ drag = false; globe.classList.remove('drag'); vel = Math.max(-.12, Math.min(.12, vel)); }
  addEventListener('pointerup', up); addEventListener('pointercancel', up);
  tiles.forEach(function(t){
    var el = t.el;
    el.addEventListener('pointerenter', function(e){ if (e.pointerType === 'mouse') hover = t; });
    el.addEventListener('pointerleave', function(){ hover = null; });
    el.addEventListener('focus', function(){ hover = t; });
    el.addEventListener('blur', function(){ hover = null; });
    el.addEventListener('dragstart', function(e){ e.preventDefault(); });
    el.addEventListener('click', function(e){
      if (moved > 6) { e.preventDefault(); return; }
      if (reduce || open || e.metaKey || e.ctrlKey) return;
      e.preventDefault(); open = true;
      var sc = Math.min(globe.clientHeight * .7 / (t.h * S), globe.clientWidth * .8 / (t.w * S));
      tiles.forEach(function(o){ o.el.style.transition = 'opacity .35s, transform .7s cubic-bezier(.7,0,.2,1)'; if (o !== t) o.el.style.opacity = 0; });
      el.style.zIndex = 300; el.style.opacity = 1; el.style.transform = 'translate3d(0,0,0) scale(' + sc.toFixed(3) + ')';
      setTimeout(function(){ location.href = el.href; }, 720);
    });
  });
  addEventListener('pageshow', function(e){ if (e.persisted) location.reload(); });

  // ---- index view -----------------------------------------------------------
  function feature(p){
    document.getElementById('fName').textContent = p.name;
    document.getElementById('fText').textContent = p.short;
    document.getElementById('fMeta').textContent = p.sector + ' · ' + p.duration;
  }
  var grid = document.getElementById('grid');
  grid.innerHTML = P.map(function(p, i){ return '<a href="' + url(p) + '" data-i="' + i + '"><figure>' + visual(p, 0) + '</figure><b>' + esc(p.name) + (p.slug === 'alumable' ? ' (formerly Alumly)' : '') + '</b></a>'; }).join('');
  grid.querySelectorAll('a').forEach(function(a){
    ['pointerenter', 'focus'].forEach(function(ev){ a.addEventListener(ev, function(){ feature(P[a.dataset.i]); }); });
  });
  document.getElementById('count').textContent = '(' + P.length + ')';
  feature(P[0]);

  var views = [].slice.call(document.querySelectorAll('[data-view]'));
  views.forEach(function(b){
    b.addEventListener('click', function(){
      works.classList.toggle('list', b.dataset.view === 'list');
      views.forEach(function(o){ o.classList.toggle('on', o === b); });
      works.scrollIntoView(); fit();
    });
  });
  var dock = document.getElementById('dock');
  function onScroll(){
    var r = works.getBoundingClientRect();
    visible = r.top < innerHeight && r.bottom > 0;
    dock.classList.toggle('tabs', r.top < 80 && r.bottom > 200 && !dock.classList.contains('open'));
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
