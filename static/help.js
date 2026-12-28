/* Help home (/help): old /help#anchor links go to their topic page, and the search box
   lists the questions whose title or answer match (case- and accent-insensitive).
   Without JS the box stays hidden and the index is all there is. */
(function () {
  var hash = window.location.hash.slice(1);
  if (hash) {
    var target = document.querySelector('[data-help-id="' + CSS.escape(hash) + '"]');
    if (target) window.location.replace(target.getAttribute('href'));
  }

  var box = document.getElementById('helpSearchBox');
  var input = document.getElementById('helpSearch');
  if (!box || !input) return;
  var index = document.getElementById('helpIndex');
  var list = document.getElementById('helpResults');
  var nothing = document.getElementById('helpNothing');

  function plain(s) {
    return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
  }

  var results = Array.prototype.map.call(list.querySelectorAll('.sc-help-result'), function (el) {
    return { el: el, text: plain(el.dataset.text) };
  });

  function apply() {
    var words = plain(input.value).split(' ').filter(Boolean);
    var found = 0;
    results.forEach(function (r) {
      var match = words.length > 0 && words.every(function (w) { return r.text.indexOf(w) >= 0; });
      r.el.classList.toggle('d-none', !match);
      if (match) found++;
    });
    index.classList.toggle('d-none', words.length > 0);
    list.classList.toggle('d-none', found === 0);
    nothing.classList.toggle('d-none', words.length === 0 || found > 0);
  }

  box.classList.remove('d-none');
  input.addEventListener('input', apply);
  apply();   // the browser may restore a typed value on "back"
})();
