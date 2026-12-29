/* dataLayer events. GTM listens to these names: contact_click, generate_lead, view_results.
   page_type, industry and site_language are pushed in <head>, before GTM loads. */
(function(){
  var dl = window.dataLayer = window.dataLayer || [], ctx = window.siteContext || {};
  function push(name, data){
    var o = {event: name}, k;
    for (k in ctx) o[k] = ctx[k];
    for (k in data) o[k] = data[k];
    dl.push(o);
  }
  function place(el){
    return el.closest('.wa-float') ? 'floating_button' : el.closest('.topbar') ? 'header'
      : el.closest('.hero') ? 'hero' : el.closest('.contact') ? 'contact_section' : 'page_body';
  }
  document.addEventListener('click', function(e){
    var t = e.target.closest ? e.target : null, a = t && t.closest('a[href]'), b = t && t.closest('[data-set],[data-proof],[data-plan],.proof button,.plan button');
    if (a) {
      var h = a.getAttribute('href'), m = /^https:\/\/wa\.me\//.test(h) ? 'whatsapp' : /^mailto:/.test(h) ? 'email' : /^tel:/.test(h) ? 'phone' : '';
      if (m) push('contact_click', {method: m, click_location: place(a)});
    }
    if (b) {
      var img = b.querySelector('img'), s = b.dataset.set || b.dataset.full || (b.dataset.proof && 'proof-' + b.dataset.proof + '.webp') || (b.dataset.plan && 'plan-' + b.dataset.plan + '-1.webp') || (img && img.getAttribute('src')) || '';
      var p = /(proof|plan)-([\w-]+?)(?:-\d+)?(?:-s)?\.webp/.exec(s);
      if (p) push('view_results', {client: p[2].replace(/-full$/, ''), content_type: p[1] === 'proof' ? 'results_table' : 'media_plan'});
    }
  }, true);
  /* fixed codes, so the Arabic and English forms report the same values */
  var MK = ['saudi_arabia','uae','egypt','other_gulf','other'], BD = ['under_1000','1000_to_5000','5000_to_10000','over_10000','not_decided'];
  document.addEventListener('submit', function(e){
    var f = e.target; if (f.id !== 'brief') return;
    push('generate_lead', {method: 'brief_form', market: MK[f.elements.market.selectedIndex], budget: BD[f.elements.budget.selectedIndex],
      platforms: [].map.call(f.querySelectorAll('input[name=pf]:checked'), function(i){ return i.value.toLowerCase(); }).join(',') || 'none'});
  }, true);
})();
