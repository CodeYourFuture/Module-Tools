#!/usr/bin/env node
import { readFileSync } from "node:fs";

const args = process.argv.slice(2);
const files = args.filter((arg) => !arg.startsWith("-"));

const l = args.includes("-l");
const w = args.includes("-w");
const c = args.includes("-c");
const noFlags = !l && !w && !c;

const total = { lines: 0, words: 0, bytes: 0 };

function print(counts, name) {
  let line = "";
  if (l || noFlags) {
    line += String(counts.lines).padStart(8);
  }
  if (w || noFlags) {
    line += String(counts.words).padStart(8);
  }
  if (c || noFlags) {
    line += String(counts.bytes).padStart(8);
  }
  console.log(line + " " + name);
}

for (const file of files) {
  const content = readFileSync(file, "utf-8");

  const counts = {
    lines: content.split("\n").length - 1,
    words: content.split(/\s+/).filter((word) => word !== "").length,
    bytes: Buffer.byteLength(content),
  };

  total.lines += counts.lines;
  total.words += counts.words;
  total.bytes += counts.bytes;

  print(counts, file);
}

if (files.length > 1) {
  print(total, "total");
}
