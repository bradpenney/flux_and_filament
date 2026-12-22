// Heading ids the old MkDocs sites made (Python-Markdown's toc slugify, and
// its _1, _2 for repeats), so every #anchor that pointed at an old page still
// lands once the page has moved here. Astro keeps an id that is already set.
const textOf = (node) => (node.type === 'text' ? node.value : (node.children ?? []).map(textOf).join(''));

export function slugify(value) {
  return value.normalize('NFKD').replace(/[^\x00-\x7F]/g, '')
    .replace(/[^\w\s-]/g, '').trim().toLowerCase().replace(/[-\s]+/g, '-');
}

export default function rehypeSlugs() {
  return (tree) => {
    const seen = new Set();
    const walk = (node) => {
      if (node.type === 'element' && /^h[1-6]$/.test(node.tagName)) {
        node.properties ??= {};
        if (!node.properties.id) {
          let id = slugify(textOf(node)), n = 0;
          const base = id;
          while (seen.has(id)) id = `${base}_${++n}`;
          node.properties.id = id;
        }
        seen.add(node.properties.id);
      }
      for (const child of node.children ?? []) walk(child);
    };
    walk(tree);
  };
}
