(function(){
  var dock = document.getElementById('dock');
  var clock = document.getElementById('clock');
  function tick(){ clock.textContent = new Date().toLocaleTimeString('en-GB'); }
  tick(); setInterval(tick, 1000);
  document.getElementById('menuBtn').addEventListener('click', function(e){
    e.stopPropagation();
    var open = dock.classList.toggle('open');
    this.setAttribute('aria-expanded', open); this.textContent = open ? '✕ Close' : '⠿ Menu';
  });
  function close(){ dock.classList.remove('open'); var b = document.getElementById('menuBtn'); b.textContent = '⠿ Menu'; b.setAttribute('aria-expanded', false); }
  addEventListener('click', function(e){ if (!dock.contains(e.target) || e.target.tagName === 'A') close(); });
  addEventListener('keydown', function(e){ if (e.key === 'Escape') close(); });
  document.getElementById('theme').addEventListener('click', function(){
    var d = document.documentElement.classList.toggle('dark');
    try { localStorage.setItem('theme', d ? 'dark' : 'light'); } catch(e){}
  });
})();
