'use strict';
(function () {
  var year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Scroll-reveal for cards/sections.
  var revealEls = document.querySelectorAll('.reveal');
  if (reduced || !('IntersectionObserver' in window)) {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  // Gentle 3D tilt on the hero scene (pointer devices only).
  var scene = document.getElementById('scene');
  if (scene && !reduced && window.matchMedia('(hover: hover)').matches) {
    var stage = scene.parentElement;
    stage.addEventListener('pointermove', function (event) {
      var r = stage.getBoundingClientRect();
      var dx = (event.clientX - r.left) / r.width - 0.5;
      var dy = (event.clientY - r.top) / r.height - 0.5;
      scene.style.transform =
        'rotateX(' + (4 - dy * 7).toFixed(2) + 'deg) rotateY(' + (-7 + dx * 10).toFixed(2) + 'deg)';
    });
    stage.addEventListener('pointerleave', function () { scene.style.transform = ''; });
  }

  var form = document.getElementById('lead-form');
  var status = document.getElementById('form-status');
  if (!form) return;

  // CTA links with data-service preselect the matching form option.
  document.querySelectorAll('[data-service]').forEach(function (link) {
    link.addEventListener('click', function () {
      var select = form.querySelector('select[name="service"]');
      if (select) select.value = link.getAttribute('data-service');
    });
  });

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var data = Object.fromEntries(new FormData(form).entries());
    data.consent = form.querySelector('input[name="consent"]').checked;
    var button = form.querySelector('button[type="submit"]');
    button.disabled = true;
    button.textContent = 'Sending…';
    status.className = 'form-status';
    status.textContent = '';

    fetch('/api/leads', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    })
      .then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (body) {
          return { ok: res.ok, body: body };
        });
      })
      .then(function (result) {
        if (result.ok) {
          form.reset();
          status.className = 'form-status ok';
          status.textContent = 'Thank you — your enquiry is saved. We will call or WhatsApp you back shortly. For anything urgent, WhatsApp us on +91 95791 71771.';
        } else {
          var fields = result.body && result.body.fields;
          var first = fields ? Object.values(fields)[0] : null;
          status.className = 'form-status err';
          status.textContent = first || (result.body && result.body.error) || 'Something went wrong. Please WhatsApp us on +91 95791 71771 instead.';
        }
      })
      .catch(function () {
        status.className = 'form-status err';
        status.textContent = 'Network error. Please WhatsApp us on +91 95791 71771 instead.';
      })
      .finally(function () {
        button.disabled = false;
        button.textContent = 'Request a callback';
      });
  });
})();
