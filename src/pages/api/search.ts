import type { APIRoute } from 'astro';
import { createFromSource } from 'fumadocs-core/search/server';

import { source } from '@/docs/source';

// One index for both languages; the default multilingual tokenizer also splits Chinese text.
const server = createFromSource(source);

export const prerender = true;
export const GET: APIRoute = () => server.staticGET();
