// @ts-check
import { defineConfig } from 'astro/config';
import expressiveCode from 'astro-expressive-code';
import { readFileSync } from 'node:fs';

// Shiki has no G-code grammar: ours colours G words, M words, axes and comments
const gcode = JSON.parse(readFileSync(new URL('./src/grammars/gcode.tmLanguage.json', import.meta.url), 'utf8'));
import { pluginLineNumbers } from '@expressive-code/plugin-line-numbers';
import { pluginAnnotations } from './src/plugins/ec-annotations.mjs';
import remarkDirective from 'remark-directive';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import remarkFlux from './src/plugins/remark-flux.mjs';
import rehypeSlugs from './src/plugins/rehype-slugs.mjs';

export default defineConfig({
  site: 'https://fluxandfilament.io',
  trailingSlash: 'always',
  integrations: [
    expressiveCode({
      themes: ['github-light'],
      shiki: { langs: [gcode] },
      plugins: [pluginLineNumbers(), pluginAnnotations()],
      defaultProps: { showLineNumbers: true, wrap: true },
      styleOverrides: {
        borderRadius: '2px',
        borderColor: '#c5c1b8',  // the palette's --rule
        codeBackground: '#ebe8e2',  // a shade lighter than the warm-grey page
        codeFontFamily: "'IBM Plex Mono', ui-monospace, monospace",
        codeFontSize: '0.86rem',
        uiFontFamily: "'Literata Variable', Georgia, serif",
        frames: { editorTabBarBackground: '#d8d4cc', editorActiveTabBackground: '#ebe8e2', editorActiveTabIndicatorTopColor: '#356f88', terminalTitlebarBackground: '#d8d4cc', terminalBackground: '#ebe8e2', frameBoxShadowCssValue: 'none' },
      },
    }),
  ],
  markdown: {
    remarkPlugins: [remarkDirective, remarkFlux, [remarkMath, { singleDollarTextMath: false }]],  // prices use $; math is $$
    rehypePlugins: [rehypeSlugs, rehypeKatex],
  },
});
