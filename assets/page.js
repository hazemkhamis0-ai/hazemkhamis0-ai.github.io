(function(){
  var lb = document.getElementById('lb'), im = lb.querySelector('img'), set = [], at = 0;
  var pv = document.getElementById('lbPrev'), nx = document.getElementById('lbNext');
  function show(i){ at = (i + set.length) % set.length; im.src = set[at]; pv.hidden = nx.hidden = set.length < 2; }
  document.querySelectorAll('[data-set]').forEach(function(b){ b.addEventListener('click', function(){ set = b.dataset.set.split(' '); im.alt = b.dataset.alt; show(0); lb.showModal(); }); });
  pv.addEventListener('click', function(){ show(at - 1); });
  nx.addEventListener('click', function(){ show(at + 1); });
  document.getElementById('lbClose').addEventListener('click', function(){ lb.close(); });
  lb.addEventListener('click', function(e){ if (e.target === lb) lb.close(); });
  lb.addEventListener('keydown', function(e){
    if (set.length < 2 || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
    show(at + ((e.key === 'ArrowRight') !== (document.documentElement.dir === 'rtl') ? 1 : -1));
  });
  var c = document.querySelector('.fbar [aria-current]'), f = document.querySelector('.fbar');
  if (c) { var a = c.getBoundingClientRect(), r = f.getBoundingClientRect(); f.scrollLeft += a.left - r.left - (r.width - a.width) / 2; }
})();
