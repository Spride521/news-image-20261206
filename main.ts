// news-image-20261206: copies the pre-rendered 6 December 2026 news image
// (assets/entry.png) to the grader's output path. Pure copy: byte-identical
// on every run, no network, no randomness, no wall-clock use.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "assets", "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
