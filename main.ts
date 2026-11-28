// Entry for make.fun "news-image-20261127": sums up the world news of
// Friday 27 November 2026 in one 1024x1024 newspaper page (48 stories).
// The page is entry.png beside this file (drawn by build_image.py); this
// program copies it to the output directory and self-checks the gate's
// limits so a bad picture is loud on stderr before it is ever graded.
// Node 22, standard library only, no network. Outside the grader,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(src, join(outDir, 'entry.png'));

const bytes = readFileSync(src);
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;
if (bytes.length > MAX_BYTES) {
  console.error(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES}-byte cap`);
}
const isPng = bytes.length > 24 && bytes.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const isJpeg = bytes.length > 3 && bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff;
if (isPng) {
  const w = bytes.readUInt32BE(16);
  const h = bytes.readUInt32BE(20);
  if (w > MAX_SIDE || h > MAX_SIDE) console.error(`entry.png is ${w}x${h}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
} else if (!isJpeg) {
  console.error('entry.png is neither a PNG nor a JPEG by its first bytes');
}
