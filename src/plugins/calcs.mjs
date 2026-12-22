// The bench calculators, as HTML. remark-flux puts one in an article where it
// meets its directive (::ledcalc and so on); the Chart Table page (src/pages/
// chart-table.astro) shows them all. Calculators.astro wires them, wherever they are.
// To add one: write its HTML here, add it to CALCS and to CALC_INFO, put its
// directive in the article that teaches its method, and wire it in Calculators.astro.

const DBCALC = `<div class="calc" data-calc="db">
<p class="calc-title">Work a chain</p>
<p class="calc-help">Start with a power, then add each stage's gain or loss in dB. The total is added first and converted once, as the article does it.</p>
<div class="calc-row"><label for="db-start">Starting power</label><input id="db-start" type="number" value="2" min="0" step="any" inputmode="decimal"><span class="calc-unit">W</span></div>
<ol class="calc-stages"></ol>
<p><button type="button" class="calc-add">Add a stage</button></p>
<p class="calc-out" aria-live="polite"></p>
</div>`;


// The bench calculators (Calculators.astro wires them). Each sits in the article that teaches its method,
// and computes it the article's way: the numbers it starts with are that article's worked example.
const row = (id, label, value, unit, extra = '') =>
  `<div class="calc-row"><label for="${id}">${label}</label><input id="${id}" type="number" value="${value}" min="0" step="any" inputmode="decimal"${extra}><span class="calc-unit">${unit}</span></div>`;

const LEDCALC = `<div class="calc" data-calc="led">
<p class="calc-title">Size an LED resistor</p>
<p class="calc-help">The article's four steps: the exact resistance, the next E12 value up, then the current it really gives, the worst case and the resistor's power.</p>
<p class="calc-presets">Kingbright WP7113 at 20 mA: <button type="button" data-vf="1.85" data-vfmax="2.5">Red</button> <button type="button" data-vf="2.2" data-vfmax="2.5">Green</button> <button type="button" data-vf="3.3" data-vfmax="4.0">Blue</button></p>
${row('led-vs', 'Supply', 5, 'V')}
${row('led-vf', 'Forward voltage, typical', 1.85, 'V')}
${row('led-vfmax', 'Forward voltage, maximum', 2.5, 'V')}
${row('led-n', 'LEDs in series', 1, '', ' step="1" min="1"')}
${row('led-i', 'Target current', 15, 'mA')}
<p class="calc-out" aria-live="polite"></p>
</div>`;

const DIVCALC = `<div class="calc" data-calc="divider">
<p class="calc-title">Work a divider</p>
<p class="calc-help">Unloaded output, the current and power it wastes, its output resistance (R1 and R2 in parallel), and what a load does to it. Leave the load empty for none.</p>
${row('div-vin', 'Supply', 9, 'V')}
${row('div-r1', 'R1 (top)', 10000, 'Ω')}
${row('div-r2', 'R2 (bottom)', 10000, 'Ω')}
${row('div-load', 'Load', 1000, 'Ω')}
<p class="calc-out" aria-live="polite"></p>
</div>`;

const BANDS = ['Black','Brown','Red','Orange','Yellow','Green','Blue','Violet','Grey','White'];
const opts = (list, sel) => list.map(([v, t]) => `<option value="${v}"${v === sel ? ' selected' : ''}>${t}</option>`).join('');
const digit = (id, label, sel) => `<div class="calc-row"><label for="${id}">${label}</label><select id="${id}">${opts(BANDS.map((c, i) => [String(i), `${c} (${i})`]), sel)}</select></div>`;
const MULTS = [...BANDS.map((c, i) => [String(i), `${c} (×${(10 ** i).toLocaleString('en-CA')})`]), ['-1', 'Gold (×0.1)'], ['-2', 'Silver (×0.01)']];
const TOLS = [['1', 'Brown (±1%)'], ['2', 'Red (±2%)'], ['5', 'Gold (±5%)'], ['10', 'Silver (±10%)'], ['20', 'No band (±20%)']];
const COLCALC = `<div class="calc" data-calc="colour">
<p class="calc-title">Read a resistor</p>
<p class="calc-help">Pick the bands from the clustered end. Four bands carry two digits; five-band precision parts carry three.</p>
<div class="calc-row"><span class="calc-label">Bands</span><label><input type="radio" name="col-n" value="4" checked> Four</label><label><input type="radio" name="col-n" value="5"> Five</label></div>
<svg class="calc-resistor" viewBox="0 0 320 64" aria-hidden="true"><line x1="0" y1="32" x2="320" y2="32" stroke="#6b6f70" stroke-width="4"/><rect x="60" y="10" width="200" height="44" rx="18" fill="#d8c49a" stroke="#1f2b31"/><g class="calc-bands"></g></svg>
${digit('col-d1', 'Band 1, digit', '2')}
${digit('col-d2', 'Band 2, digit', '2')}
<div class="calc-row col-five" hidden><label for="col-d3">Band 3, digit</label><select id="col-d3">${opts(BANDS.map((c, i) => [String(i), `${c} (${i})`]), '0')}</select></div>
<div class="calc-row"><label for="col-m">Multiplier</label><select id="col-m">${opts(MULTS, '1')}</select></div>
<div class="calc-row"><label for="col-t">Tolerance</label><select id="col-t">${opts(TOLS, '5')}</select></div>
<p class="calc-out" aria-live="polite"></p>
</div>`;

const ANTCALC = `<div class="calc" data-calc="antenna">
<p class="calc-title">Cut an antenna</p>
<p class="calc-help">The article's starting lengths for a frequency. Cut long and trim with an analyzer: the formulas are a start, not the answer.</p>
${row('ant-f', 'Frequency', 14.2, 'MHz')}
<p class="calc-out" aria-live="polite"></p>
</div>`;

export const CALCS = { ledcalc: LEDCALC, dividercalc: DIVCALC, colourcalc: COLCALC, dbcalc: DBCALC, antennacalc: ANTCALC };

// What each one works out, for the Chart Table. The page fails the build if a
// calculator here is in no article, or one in CALCS is missing here.
export const CALC_INFO = {
  ledcalc: { name: 'LED series resistor', does: 'The resistor an LED needs from a given supply, the next standard value up, the current it really gives and the power the resistor burns.' },
  dividercalc: { name: 'Voltage divider', does: 'The output of two resistors across a supply, the current and power they waste, and what a load does to the output.' },
  colourcalc: { name: 'Resistor colour code', does: 'A resistor’s value and tolerance from its bands, four-band or five-band.' },
  dbcalc: { name: 'Decibel chain', does: 'A power carried through a chain of gains and losses in decibels, added first and converted once.' },
  antennacalc: { name: 'Antenna lengths', does: 'How long to cut a half-wave dipole or a quarter-wave vertical for a frequency.' },
};
