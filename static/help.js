/* Filter box of the /help page: case- and accent-insensitive, no dependency.
   Without JS the box stays hidden and the whole page is readable. */
(function () {
  var box = document.getElementById('helpSearchBox');
  var input = document.getElementById('helpSearch');
  if (!box || !input) return;
  var nothing = document.getElementById('helpNothing');
  var toc = document.getElementById('helpToc');

  function plain(s) {
    return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
  }

  var sections = Array.prototype.map.call(document.querySelectorAll('.sc-help-section'), function (section) {
    return {
      el: section,
      topics: Array.prototype.map.call(section.querySelectorAll('.sc-help-topic'), function (t) {
        return { el: t, text: plain(t.textContent) };
      })
    };
  });

  function apply() {
    var words = plain(input.value).split(' ').filter(Boolean);
    var found = 0;
    sections.forEach(function (s) {
      var shown = 0;
      s.topics.forEach(function (t) {
        var match = words.every(function (w) { return t.text.indexOf(w) >= 0; });
        t.el.classList.toggle('d-none', !match);
        if (match) shown++;
      });
      s.el.classList.toggle('d-none', shown === 0);
      found += shown;
    });
    if (toc) toc.classList.toggle('d-none', words.length > 0);
    nothing.classList.toggle('d-none', found > 0);
  }

  box.classList.remove('d-none');
  input.addEventListener('input', apply);
  apply();   // the browser may restore a typed value on "back"
})();
