/* Tech Savvy AI Car Advisor - site script */
(function () {
  'use strict';

  // The public address of the advisor app. Change this ONE line if the app address changes.
  var APP_URL = 'https://dwnvkwxtlpw5gcbwgece2a.streamlit.app';

  window.__tsReady = true;

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        links.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* ---------- Brief builder (home page) ---------- */
  var builder = document.getElementById('builder');
  if (builder) {
    var state = {
      car_type: 'Compact SUV',
      budget: 15,
      fuel: ['Petrol'],
      transmission: ['Automatic'],
      mileage: '15+ km/l',
      usage: 'Family trips'
    };

    var budgetInput = document.getElementById('budget');
    var budgetVal = document.getElementById('budget-val');
    var usageSelect = document.getElementById('usage');
    var briefText = document.getElementById('brief-text');
    var go = document.getElementById('brief-go');
    var rows = {
      car_type: document.getElementById('row-car'),
      budget: document.getElementById('row-budget'),
      fuel: document.getElementById('row-fuel'),
      transmission: document.getElementById('row-trans'),
      mileage: document.getElementById('row-mileage'),
      usage: document.getElementById('row-usage')
    };

    var budgetLabel = function () {
      return state.budget >= 60 ? '₹60 lakh or more' : '₹' + state.budget + ' lakh';
    };

    var render = function () {
      builder.querySelectorAll('.chip').forEach(function (chip) {
        var key = chip.dataset.key;
        var value = chip.dataset.value;
        var on = Array.isArray(state[key]) ? state[key].indexOf(value) !== -1 : state[key] === value;
        chip.setAttribute('aria-pressed', String(on));
      });

      budgetVal.textContent = budgetLabel();
      budgetInput.style.setProperty('--p', ((state.budget - 3) / (60 - 3)) * 100 + '%');

      var fuel = state.fuel.join(' or ');
      var trans = state.transmission.join(' or ');
      var carType = state.car_type === 'Any' ? 'Any car type' : state.car_type;

      briefText.textContent = '';
      [
        [carType, true],
        [' up to ', false], [budgetLabel(), true],
        [', ', false], [fuel, true],
        [', ', false], [trans, true],
        [' for ', false], [state.usage.toLowerCase(), true]
      ].forEach(function (part) {
        if (part[1]) {
          var span = document.createElement('span');
          span.textContent = part[0];
          briefText.appendChild(span);
        } else {
          briefText.appendChild(document.createTextNode(part[0]));
        }
      });

      rows.car_type.textContent = carType;
      rows.budget.textContent = 'Up to ' + budgetLabel();
      rows.fuel.textContent = fuel;
      rows.transmission.textContent = trans;
      rows.mileage.textContent = state.mileage === 'Any' ? 'Any mileage' : state.mileage;
      rows.usage.textContent = state.usage;

      var params = new URLSearchParams({
        car_type: state.car_type,
        budget: String(state.budget >= 60 ? 200 : state.budget),
        fuel: state.fuel.join(','),
        transmission: state.transmission.join(','),
        mileage: state.mileage,
        usage: state.usage
      });
      go.setAttribute('href', 'advisor.html?' + params.toString());
    };

    builder.addEventListener('click', function (e) {
      var chip = e.target.closest('.chip');
      if (!chip) return;
      var key = chip.dataset.key;
      var value = chip.dataset.value;
      if (chip.dataset.mode === 'multi') {
        var list = state[key];
        var at = list.indexOf(value);
        if (at !== -1) {
          if (list.length > 1) list.splice(at, 1); // keep at least one selected
        } else {
          list.push(value);
        }
      } else {
        state[key] = value;
      }
      render();
    });

    budgetInput.addEventListener('input', function () {
      state.budget = parseFloat(budgetInput.value);
      render();
    });
    usageSelect.addEventListener('change', function () {
      state.usage = usageSelect.value;
      render();
    });

    render();
  }

  /* ---------- Advisor page: show the app inside the site ---------- */
  var frame = document.getElementById('advisor-frame');
  if (frame) {
    var incoming = new URLSearchParams(window.location.search);
    var allowed = ['car_type', 'budget', 'fuel', 'transmission', 'mileage', 'usage'];
    var forApp = new URLSearchParams();
    allowed.forEach(function (key) {
      var value = incoming.get(key);
      if (value && value.length <= 120) forApp.set(key, value);
    });

    var plain = forApp.toString();
    var embedded = new URLSearchParams(forApp);
    embedded.set('embed', 'true');

    // Streamlit Community Cloud wraps every app in its own page. That wrapper cannot be shown inside
    // another site: its embed mode makes the app only 150px tall, and without embed mode its sign-in
    // step fails inside a frame. The app itself is served at /~/+/ . Showing that address fills the
    // whole frame and works even when the browser blocks third-party cookies.
    // The "Open in a new tab" links below keep using the normal address.
    frame.src = APP_URL + '/~/+/?' + embedded.toString();

    var newTab = document.querySelectorAll('[data-open-app]');
    newTab.forEach(function (a) {
      a.href = APP_URL + '/' + (plain ? '?' + plain : '');
    });

    var shell = document.getElementById('frame-wrap');
    frame.addEventListener('load', function () {
      if (shell) shell.classList.add('loaded');
      var loading = document.getElementById('frame-loading');
      if (loading) loading.style.display = 'none';
    });
  }
})();
