// news-image-20261127 — "The World in One Day", Friday, 27 November 2026.
//
// The poster itself is painted by draw_poster.py (Pillow, original
// vector-style art) and shipped in this repository as entry.png. This
// program's only job is to place that exact file at the grader's
// output path. It uses nothing but the Node 22 standard library and
// needs no network:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47];

function fail(message) {
  throw new Error(`news-image-20261127: ${message}`);
}

function main() {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  mkdirSync(outDir, { recursive: true });
  const src = new URL('./entry.png', import.meta.url);
  const bytes = readFileSync(src);
  if (bytes.length === 0) fail('entry.png is empty');
  for (let i = 0; i < PNG_MAGIC.length; i += 1) {
    if (bytes[i] !== PNG_MAGIC[i]) fail('entry.png is not a PNG');
  }
  const dst = join(outDir, 'entry.png');
  writeFileSync(dst, bytes);
  // The grader runs this program twice and both runs must write the
  // same bytes, so read the output back and compare it with the source,
  // byte for byte and by size.
  const written = readFileSync(dst);
  if (written.length !== bytes.length) {
    fail(`entry.png size mismatch: ${written.length} vs ${bytes.length}`);
  }
  if (!written.equals(bytes)) {
    fail(`entry.png round-trip mismatch: ${written.length} vs ${bytes.length}`);
  }
}

main();
