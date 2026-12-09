/* ============================================================
   מור גל אוחנה, רו״ח — מחשבון גידול הפטור על הקצבה (עמוד /prisha/gidul-ptor/)

   אחוז הפטור בשנה Y = האחוז מאישור הקיבוע
                       + (שיעור הפטור הכולל בשנה Y − השיעור הכולל בשנת הזכאות).
   תוספת בנקודות אחוז, לא הכפלה — חוזר 2/2013, §4.5.1.
   השיעורים: סעיף 9א(ב) ו־(ז) לפקודה; כמו rateForYear בכלי הקיבוע (kibua/app.js)
   ובמפת הידע (kibua/mapa-misuy-prisha.md).
   תקרת הקצבה המזכה: 9,430 ₪ בחודש ב־2024–2027 (הקפאה).
   הנחה: ההגדלות הולכות לקצבה (חלק ה' בטופס 161ד, אפשרות ג').
   ============================================================ */
(function () {
  'use strict';

  function rateForYear(y) {
    if (y < 2012) return null;
    if (y <= 2015) return 43.5;
    if (y <= 2019) return 49;
    if (y <= 2024) return 52;
    if (y === 2025) return 57;
    if (y === 2026) return 57.5;
    if (y === 2027) return 62.5;
    return 67;
  }
  var CEIL = 9430;                 // 2024–2027
  var SHOW = [2026, 2027];

  var $ = function (id) { return document.getElementById(id); };
  var yearSel = $('gpYear'), pctIn = $('gpPct'), err = $('gpErr');
  if (!yearSel || !pctIn) return;

  for (var y = 2026; y >= 2012; y--) {
    var o = document.createElement('option');
    o.value = y; o.textContent = y;
    yearSel.appendChild(o);
  }
  yearSel.value = '2020';

  function fmtPct(v) { return (Math.round(v * 100) / 100).toLocaleString('he-IL') + '%'; }
  function fmtNis(v) { return Math.round(v).toLocaleString('he-IL') + ' ₪'; }

  function clear() {
    SHOW.forEach(function (Y) { $('gpP' + Y).textContent = '—'; $('gpN' + Y).textContent = ''; });
  }

  function calc() {
    var y0 = +yearSel.value;
    var raw = String(pctIn.value).replace(',', '.').replace('%', '').trim();
    var pct = parseFloat(raw);
    var base = rateForYear(y0);
    err.textContent = '';
    if (raw === '' || isNaN(pct)) { clear(); return; }
    if (pct <= 0) { clear(); err.textContent = 'אחוז הפטור צריך להיות גדול מאפס.'; return; }
    if (pct > base) {
      clear();
      err.textContent = 'בשנת ' + y0 + ' שיעור הפטור המרבי היה ' + fmtPct(base) + '. בדקו את האחוז באישור הקיבוע.';
      return;
    }
    SHOW.forEach(function (Y) {
      var p = pct + (rateForYear(Y) - base);
      $('gpP' + Y).textContent = fmtPct(p);
      $('gpN' + Y).textContent = fmtNis(p / 100 * CEIL) + ' בחודש פטורים';
    });
  }

  yearSel.addEventListener('change', calc);
  pctIn.addEventListener('input', calc);
  calc();
})();
