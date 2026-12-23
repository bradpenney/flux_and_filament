// Code annotations: a comment ending a line, such as `; (3)`, becomes a numbered badge linked to item 3 of
// the ordered list that follows the block. remark-flux pairs the block with its list and passes an id in
// the meta (annotations="note-2"); this plugin takes the markers out of the code, so a copied block is
// clean, and draws the badges.
import { h, getClassNames } from '@expressive-code/core/hast';

export const MARK = /\s*(?:;|#|\/\/|--)\s*\((\d+)\)\s*$/;
const blocks = new WeakMap();

export function pluginAnnotations() {
  return {
    name: 'annotations',
    hooks: {
      preprocessCode: ({ codeBlock }) => {
        const id = codeBlock.metaOptions.getString('annotations');
        if (!id) return;
        const marks = new Map();
        codeBlock.getLines().forEach((line, i) => {
          const m = line.text.match(MARK);
          if (!m) return;
          marks.set(i, m[1]);
          line.editText(m.index, line.text.length, '');
        });
        blocks.set(codeBlock, { id, marks });
      },
      postprocessRenderedLine: ({ codeBlock, lineIndex, renderData }) => {
        const found = blocks.get(codeBlock);
        const n = found?.marks.get(lineIndex);
        if (!n) return;
        const line = renderData.lineAst;
        const code = line.children.find((c) => c.type === 'element' && getClassNames(c).includes('code')) ?? line;
        code.children.push(h('a', { class: 'annot', href: `#${found.id}-${n}`, 'aria-label': `Note ${n}` }, n));
      },
    },
  };
}
