// Turns the converter's directives into HTML.
//
//   :::tip[Title]            -> <aside class="callout callout-tip">
//   :::question[Title]{collapsed} / {open}  -> <details class="callout ...">
//   :::about                 -> <div class="about">   (the line under the title)
//   :::recap                 -> <div class="recap">
//   :::cards                 -> <div class="cards">     (a topic's articles, one card each)
//   :::grid                  -> a card grid in the body, set like the recap
//   ::::tabs + :::tab[Name]  -> alternatives (Material's content tabs), one after another
//   ::topicmap               -> the topic's route map, from src/assets/maps/
//   ::flashcards             -> the page's deck, from front matter `deck`
//   ::dbcalc ::ledcalc ::dividercalc ::colourcalc ::antennacalc -> the bench calculators (wired by Calculators.astro)
//
// Text directives (":word" inside prose) are put back as plain text: the
// sources never use them, so any match is a false positive like "S9:on".
import { readFileSync } from 'node:fs';
import { basename, dirname, join } from 'node:path';
import { visit, SKIP } from 'unist-util-visit';

const LABELS = { tip: 'Tip', warning: 'Warning', danger: 'Danger', info: 'Info', question: 'Question', example: 'Example', abstract: 'Summary' };

const text = (value) => ({ type: 'text', value });
const el = (hName, children, hProperties = {}) => ({ type: 'paragraph', data: { hName, hProperties }, children });

function inlineMd(s) {
  // the deck strings carry only *emphasis*
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\*([^*]+)\*/g, '<em>$1</em>');
}

function flashcards(deck) {
  if (!deck) throw new Error('::flashcards needs a `deck` in front matter');
  return [
    { type: 'heading', depth: 2, children: [text('Flashcards')] },
    {
      type: 'html',
      value:
        `<div class="deck"><p>${inlineMd(deck.blurb)}</p>` +
        `<p><a class="deck-add" href="${deck.file}" download>Add ${deck.cards} cards to Anki</a></p>` +
        `<p class="deck-detail">${inlineMd(deck.detail)}</p></div>`,
    },
  ];
}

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

export default function remarkFlux() {
  return (tree, file) => {
    const fm = file.data.astro?.frontmatter ?? {};
    visit(tree, (node, index, parent) => {
      if (node.type === 'textDirective') {
        parent.children.splice(index, 1, text(':' + node.name), ...(node.children ?? []));
        return [SKIP, index];
      }
      if (node.type === 'leafDirective') {
        if (node.name === 'flashcards') {
          const nodes = flashcards(fm.deck);
          parent.children.splice(index, 1, ...nodes);
          return [SKIP, index + nodes.length];
        }
        if (node.name === 'topicmap') {
          // drawn by tools/maps.py from the structure; inlined so its links work
          const section = basename(dirname(file.path));
          const slug = basename(file.path, '.md');
          const dir = join(file.cwd, 'src/assets/maps', section);
          // the wide map, then the phone's single column; CSS shows the one that fits
          const svg = readFileSync(join(dir, `${slug}.svg`), 'utf8') + readFileSync(join(dir, `${slug}-tall.svg`), 'utf8');
          parent.children.splice(index, 1, { type: 'html', value: `<figure class="map-wrap">${svg}</figure>` });
          return [SKIP, index + 1];
        }
        const CALCS = { dbcalc: DBCALC, ledcalc: LEDCALC, dividercalc: DIVCALC, colourcalc: COLCALC, antennacalc: ANTCALC };
        if (node.name in CALCS) {
          parent.children.splice(index, 1, { type: 'html', value: CALCS[node.name] });
          return [SKIP, index + 1];
        }
        throw new Error(`unknown leaf directive ::${node.name} in ${file.path}`);
      }
      if (node.type !== 'containerDirective') return;

      const name = node.name;
      const attrs = node.attributes ?? {};
      const label = node.children[0]?.data?.directiveLabel ? node.children.shift().children : null;

      if (name === 'about' || name === 'recap' || name === 'cards' || name === 'tabs') {
        node.data = { hName: 'div', hProperties: { className: [name] } };
        return;
      }
      if (name === 'grid') { // a card grid in the body, set like the recap
        node.data = { hName: 'div', hProperties: { className: ['recap', 'grid'] } };
        return;
      }
      if (name === 'tab') { // one of a set of alternatives, shown in turn under its name
        if (!label) throw new Error(`:::tab needs a [name] in ${file.path}`);
        node.data = { hName: 'section', hProperties: { className: ['tab'] } };
        node.children.unshift(el('p', label, { className: ['tab-name'] }));
        return;
      }
      if (!(name in LABELS)) throw new Error(`unknown directive :::${name} in ${file.path}`);
      const title = label ?? [text(LABELS[name])];
      const className = ['callout', `callout-${name}`];
      if ('collapsed' in attrs || 'open' in attrs) {
        node.data = { hName: 'details', hProperties: { className, open: 'open' in attrs || undefined } };
        node.children.unshift(el('summary', title));
      } else {
        node.data = { hName: 'aside', hProperties: { className } };
        node.children.unshift(el('p', title, { className: ['callout-title'] }));
      }
    });
  };
}
