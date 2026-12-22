// The sections of the bench, from src/data/sections.json: the one place a
// section is defined, read by the Python tools too. Colours follow the chart:
// magenta is what charts use for radio beacons; Electronics takes buoy red, CNC depth blue.
import data from './sections.json';

type Section = { name: string; colour: string; blurb: string };
export const SECTIONS: Record<string, Section> = Object.fromEntries(
  Object.entries(data.sections).map(([key, s]) => [key, { name: s.name, colour: s.colour, blurb: s.blurb }]),
);

export type SectionKey = string;
