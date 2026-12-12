import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    category: z.enum(['VFX', 'Real-Time', 'Generative AI', 'Design', 'Code', 'Product Management']),
    year: z.number(),
    role: z.string(),
    tools: z.array(z.string()).default([]),
    summary: z.string(),
    thumbnail: z.string(),          // image path in /public or URL
    previewClip: z.string().optional(), // short muted mp4 for hover
    vimeoId: z.string().optional(),     // main video / breakdown
    before: z.string().optional(),      // before/after slider images
    after: z.string().optional(),
    link: z.string().optional(),        // repo or live demo
    externalUrl: z.string().optional(), // if set, the grid card opens this URL instead of a project page
    // A set of images/videos shown in an expanding card and a gallery on the project page
    gallery: z.array(z.object({
      type: z.enum(['image', 'video']),
      src: z.string(),
      poster: z.string().optional(),
      label: z.string().optional(),
    })).optional(),
    order: z.number().default(0),
  }),
});

export const collections = { projects };
