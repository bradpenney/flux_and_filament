import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

import sectionsData from './data/sections.json';

// the sections, from src/data/sections.json
const SECTIONS = Object.keys(sectionsData.sections) as [string, ...string[]];

const pages = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content' }),
  schema: z.object({
    title: z.string().max(80),
    heading: z.string(),
    // the estate standard: a search result shows about 160 characters
    description: z.string().max(160),
    date: z.string(),
    section: z.enum(SECTIONS),
    level: z.enum(['Beginner', 'Intermediate', 'Advanced']).optional(),
    kind: z.enum(['topic', 'standalone']).optional(),  // standalone: outside every topic (Start Here, a shelf's overview)
    deck: z
      .object({ file: z.string(), cards: z.number().int().max(20), blurb: z.string(), detail: z.string() })
      .optional(),
  }),
});

export const collections = { pages };
