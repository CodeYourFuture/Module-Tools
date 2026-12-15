#!/usr/bin/env node
import { readFileSync } from "node:fs";

const args = process.argv.slice(2);
const files = args.filter((arg) => !arg.startsWith("-"));

const showLines = args.includes("-l");
const showWords = args.includes("-w");
const showBytes = args.includes("-c");
const noFlags = !showLines && !showWords && !showBytes;

const total = { lines: 0, words: 0, bytes: 0 };

function print(counts, name) {
  let line = "";
  if (showLines || noFlags) {
    line += String(counts.lines).padStart(8);
  }
  if (showWords || noFlags) {
    line += String(counts.words).padStart(8);
  }
  if (showBytes || noFlags) {
    line += String(counts.bytes).padStart(8);
  }
  console.log(line + " " + name);
}

for (const file of files) {
  let content;

  try {
    content = readFileSync(file, "utf-8");
  } catch {
    console.error("wc: " + file + ": open: No such file or directory");
    process.exitCode = 1;
    continue;
  }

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
