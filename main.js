// AEMEKA Hospitality — small enhancements. No dependencies.
(function () {
  // Mobile navigation
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Treatment category filter
  var buttons = document.querySelectorAll('.filter-btn');
  var grid = document.getElementById('treatmentGrid');
  if (buttons.length && grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.t-card'));
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.getAttribute('data-cat');
        buttons.forEach(function (b) {
          b.classList.remove('pill--accent');
          b.classList.add('pill--muted');
          b.setAttribute('aria-pressed', 'false');
        });
        btn.classList.remove('pill--muted');
        btn.classList.add('pill--accent');
        btn.setAttribute('aria-pressed', 'true');
        cards.forEach(function (card) {
          var cardCat = card.querySelector('.cat');
          var show = cat === 'all' || (cardCat && cardCat.textContent.trim() === cat);
          card.style.display = show ? '' : 'none';
        });
      });
    });
  }

  // Enquiry form: compose a mailto so the site stores nothing.
  var form = document.getElementById('enquiryForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var get = function (id) {
        var el = document.getElementById(id);
        return el ? el.value.trim() : '';
      };
      if (!get('name') || !get('email') || !get('country')) {
        alert('Please fill in your name, country and email so we can reply.');
        return;
      }
      var lines = [
        'Name: ' + get('name'),
        'Writing as: ' + get('iam'),
        'Country: ' + get('country'),
        'Email: ' + get('email'),
        'Phone / WhatsApp: ' + get('phone'),
        'Treatment: ' + get('treatment'),
        'When: ' + get('when'),
        '',
        'Case:',
        get('message'),
        '',
        'I will attach my reports to this email.'
      ];
      var subject = 'Treatment enquiry — ' + get('name') + ' (' + get('country') + ')';
      window.location.href = 'mailto:hello@example.com?subject=' +
        encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
    });
  }
})();
