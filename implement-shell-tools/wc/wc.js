import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const files = args.filter((arg) => !arg.startsWith("-"));
let showLines = args.includes("-l");
let showWords = args.includes("-w");
let showBytes = args.includes("-c");
if (!showLines && !showWords && !showBytes) {
  showLines = true;
  showWords = true;
  showBytes = true;
}

function formatLine(counts, name) {
  let line = "";
  if (showLines) line += String(counts.lines).padStart(8);
  if (showWords) line += String(counts.words).padStart(8);
  if (showBytes) line += String(counts.bytes).padStart(8);
  return line + " " + name + "\n";
}

const total = { lines: 0, words: 0, bytes: 0 };

for (const file of files) {
  let data;
  try {
    data = await fs.readFile(file);
  } catch (error) {
    process.stderr.write(`wc: ${file}: open: No such file or directory\n`);
    process.exitCode = 1;
    continue;
  }
  const text = data.toString("utf-8");
  const counts = {
    lines: text.split("\n").length - 1,
    words: text.split(/\s+/).filter((word) => word !== "").length,
    bytes: data.length,
  };
  process.stdout.write(formatLine(counts, file));
  total.lines += counts.lines;
  total.words += counts.words;
  total.bytes += counts.bytes;
}

if (files.length > 1) {
  process.stdout.write(formatLine(total, "total"));
}
