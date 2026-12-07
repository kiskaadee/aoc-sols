import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const aoc2026 = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./content/2026" }),
  schema: z.object({
    day: z.coerce.number().int().min(1).max(25),
    title: z.string(),
    stars: z.coerce.number().int().min(0).max(2).default(0),
    status: z.string().default("draft"),
    topics: z.array(z.string()).default([]),
  }),
});

export const collections = { aoc2026 };
