// AEMEKA Hospitality — small enhancements. No dependencies.
(function () {
  // Where the case desk API lives. Leave empty and the enquiry form composes an
  // email instead, so the site works whether or not the backend is deployed.
  // When the backend is live, put its origin here, for example:
  //   var API_BASE = 'https://aemeka-case-desk.onrender.com';
  var API_BASE = 'https://aemeka-case-desk.onrender.com';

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

  // Enquiry form
  var form = document.getElementById('enquiryForm');
  if (form) {
    var result = document.getElementById('formResult');
    var submit = document.getElementById('formSubmit');

    var get = function (id) {
      var el = document.getElementById(id);
      return el ? el.value.trim() : '';
    };

    var show = function (kind, html) {
      if (!result) return;
      result.className = 'form-result form-result--' + kind;
      result.innerHTML = html;
      result.hidden = false;
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();

      if (!get('name') || !get('country') || !get('email')) {
        show('bad', 'Please fill in your name, country and email so we can reply.');
        return;
      }
      var consent = document.getElementById('consent');
      if (consent && !consent.checked) {
        show('bad', 'Please tick the box so we know we may reply and keep your details.');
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
        get('message')
      ];

      // No backend configured yet: hand the enquiry to the visitor's mail app.
      if (!API_BASE) {
        var subject = 'Treatment enquiry — ' + get('name') + ' (' + get('country') + ')';
        window.location.href = 'mailto:sushen6000@gmail.com?subject=' +
          encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
        return;
      }

      var data = new FormData();
      data.append('name', get('name'));
      data.append('country', get('country'));
      data.append('email', get('email'));
      data.append('phone', get('phone'));
      data.append('iam', get('iam'));
      data.append('treatment', get('treatment'));
      data.append('when', get('when'));
      data.append('message', get('message'));
      data.append('consent', 'yes');
      var idempotencyKey = (window.crypto && window.crypto.randomUUID)
        ? window.crypto.randomUUID()
        : Date.now().toString(36) + '-' + Math.random().toString(36).slice(2);
      data.append('idempotency_key', idempotencyKey);

      var files = document.getElementById('files');
      if (files && files.files) {
        for (var i = 0; i < files.files.length && i < 3; i += 1) {
          data.append('files', files.files[i]);
        }
      }

      if (submit) {
        submit.disabled = true;
        submit.textContent = 'Sending…';
      }

      var attempt = 0;
      var sendAttempt = function () {
        attempt += 1;
        var controller = new AbortController();
        var timeout = window.setTimeout(function () { controller.abort(); }, 90000);
        return fetch(API_BASE + '/api/intake', { method: 'POST', body: data, signal: controller.signal })
          .then(function (res) {
            return res.json().then(function (body) { return { ok: res.ok, status: res.status, body: body }; });
          })
          .then(function (r) {
            window.clearTimeout(timeout);
            if (r.status >= 500 && attempt < 2) return sendAttempt();
            return r;
          })
          .catch(function (err) {
            window.clearTimeout(timeout);
            if (attempt < 2) return sendAttempt();
            throw err;
          });
      };

      sendAttempt()
        .then(function (r) {
          if (r.ok && r.body.ok) {
            form.reset();
            show('ok', '<strong>Thank you — your enquiry is with us.</strong><br>' +
              'Your reference is <strong>' + r.body.ref + '</strong>. Keep it for any follow-up. ' +
              'We reply within two working days.');
            if (submit) submit.remove();
            return;
          }
          var errors = (r.body && r.body.errors) || {};
          var text = Object.keys(errors).map(function (k) { return errors[k]; }).join(' ');
          show('bad', text || 'That did not go through. Please email us directly.');
          if (submit) { submit.disabled = false; submit.textContent = 'Send enquiry'; }
        })
        .catch(function () {
          show('bad', 'The form could not reach our server. Please email us directly and we will pick it up.');
          if (submit) { submit.disabled = false; submit.textContent = 'Send enquiry'; }
        });
    });
  }
})();
