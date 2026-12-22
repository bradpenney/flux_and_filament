// "Used in other sections": for each page, the pages in OTHER sections whose text links to it.
// Read from the Markdown at build time, so it can't drift from the links themselves. Links within a
// section are left out: there the reading order already says what builds on what.
import { getCollection } from 'astro:content';
import { SECTIONS, type SectionKey } from './sections';

export interface User { title: string; url: string; section: SectionKey }

const LINK = new RegExp(`\\]\\(/(${Object.keys(SECTIONS).join('|')})/([a-z0-9_/]+?)/?(?:#[^)]*)?\\)`, 'g');
let cache: Promise<Map<string, User[]>> | null = null;

async function build() {
  const map = new Map<string, User[]>();
  for (const page of await getCollection('pages')) {
    const [section, ...rest] = page.id.split('/');
    const user: User = { title: page.data.heading, url: `/${page.id}/`, section: section as SectionKey };
    const seen = new Set<string>();
    for (const [, target, slug] of (page.body ?? '').matchAll(LINK)) {
      const key = `${target}/${slug}`;
      if (target === section || seen.has(key)) continue;
      seen.add(key);
      if (!map.has(key)) map.set(key, []);
      map.get(key)!.push(user);
    }
    void rest;
  }
  for (const list of map.values()) list.sort((a, b) => a.section.localeCompare(b.section) || a.title.localeCompare(b.title));
  return map;
}

/** The pages in other sections that link to this one, grouped by section in the site's section order. */
export async function usedBy(section: string, slug: string) {
  cache ??= build();
  const users = (await cache).get(`${section}/${slug}`) ?? [];
  return (Object.keys(SECTIONS) as SectionKey[])
    .map((s) => ({ section: s, pages: users.filter((u) => u.section === s) }))
    .filter((g) => g.pages.length > 0);
}
