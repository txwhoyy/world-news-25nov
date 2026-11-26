// The World in One Page — news-image-20261125
// Entrypoint: checks the committed entry.png (a 1024x1024 PNG, at most
// 1 MiB) and copies it to the output directory. Node 22, stdlib only.
// The image itself is drawn by render.py (Python + PIL) and committed
// alongside this file, so the program needs no network and no fonts.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
const MAX_BYTES = 1024 * 1024;
const ENTRY = new URL("./entry.png", import.meta.url);

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function pngSize(buf: Buffer): [number, number] {
  if (buf.length < 33) fail("entry.png is too small to be a PNG");
  if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
    fail("entry.png does not start with the PNG signature");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png has no IHDR chunk where one belongs");
  }
  if (buf.readUInt32BE(8) !== 13) fail("entry.png has a bad IHDR length");
  // A whole image ends with IEND: the last 12 bytes are a zero length,
  // the letters IEND, then the CRC. Refuse a truncated file.
  if (buf.toString("ascii", buf.length - 8, buf.length - 4) !== "IEND") {
    fail("entry.png does not end with an IEND chunk");
  }
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

function main(): void {
  let buf: Buffer;
  try {
    buf = readFileSync(ENTRY);
  } catch {
    fail("entry.png is missing next to main.ts");
  }
  const bytes = statSync(ENTRY).size;
  if (bytes > MAX_BYTES) {
    fail(`entry.png is ${bytes} bytes, over the 1 MiB limit`);
  }
  const [width, height] = pngSize(buf);
  if (width !== 1024 || height !== 1024) {
    fail(`entry.png is ${width}x${height}, expected exactly 1024x1024`);
  }
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  mkdirSync(outDir, { recursive: true });
  const outPath = join(outDir, "entry.png");
  copyFileSync(ENTRY, outPath);
  console.log(`wrote ${outPath} (${width}x${height}, ${bytes} bytes)`);
}

main();
