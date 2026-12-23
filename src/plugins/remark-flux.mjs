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
import { CALCS } from './calcs.mjs';
import { MARK } from './ec-annotations.mjs';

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

// A code block whose lines end in `; (1)`, `; (2)`... is annotated by the ordered list right after it.
// Pair them: the block gets an id in its meta for ec-annotations.mjs, the list and its items get the ids
// the badges link to. A marked block without a matching list stops the build.
function annotate(tree, file) {
  let k = 0;
  visit(tree, 'code', (node, index, parent) => {
    const marks = (node.value ?? '').split('\n').map((l) => l.match(MARK)?.[1]).filter(Boolean);
    if (!marks.length) return;
    const list = parent.children[index + 1];
    const want = marks.map((_, i) => String(i + 1)).join(',');
    if (list?.type !== 'list' || !list.ordered || list.children.length !== marks.length || marks.join(',') !== want) {
      throw new Error(`${file.path}: code block marks (${marks.join(',')}) need an ordered list of ${marks.length} right after it`);
    }
    const id = `note-${++k}`;
    node.meta = `${node.meta ?? ''} annotations="${id}"`.trim();
    list.data = { ...list.data, hProperties: { className: ['annotations'], id } };
    list.children.forEach((item, i) => { item.data = { ...item.data, hProperties: { id: `${id}-${i + 1}` } }; });
  });
}

export default function remarkFlux() {
  return (tree, file) => {
    const fm = file.data.astro?.frontmatter ?? {};
    annotate(tree, file);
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
