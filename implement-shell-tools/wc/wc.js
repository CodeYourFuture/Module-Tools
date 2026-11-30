import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("<files...>", "Files to count")
  .name("wc")
  .description("Print newline, word, and byte counts for each FILE.")
  .option("-l, --lines", "Print the newline counts")
  .option("-w, --words", "Print the word counts")
  .option("-c, --bytes", "Print the byte counts");

program.parse();

const files = program.args;
const opts = program.opts();

const noFlags = !opts.lines && !opts.words && !opts.bytes;
const showLines = noFlags || Boolean(opts.lines);
const showWords = noFlags || Boolean(opts.words);
const showBytes = noFlags || Boolean(opts.bytes);

function countBuffer(buffer) {
  let lines = 0;
  for (const byte of buffer) {
    if (byte === 0x0a) lines++;
  }

  const text = buffer.toString("utf8").trim();
  const words = text ? text.split(/\s+/).length : 0;
  const bytes = buffer.length;

  return { lines, words, bytes };
}

function formatRow(counts, name, width) {
  const cols = [];
  if (showLines) cols.push(String(counts.lines).padStart(width, " "));
  if (showWords) cols.push(String(counts.words).padStart(width, " "));
  if (showBytes) cols.push(String(counts.bytes).padStart(width, " "));
  cols.push(name);
  return cols.join(" ");
}

async function main() {
  const results = [];
  const total = { lines: 0, words: 0, bytes: 0 };

  for (const file of files) {
    const buffer = await fs.readFile(file);
    const counts = countBuffer(buffer);
    results.push({ name: file, ...counts });
    total.lines += counts.lines;
    total.words += counts.words;
    total.bytes += counts.bytes;
  }

  const columnCount =
    Number(showLines) + Number(showWords) + Number(showBytes);
  const width =
    results.length === 1 && columnCount === 1
      ? 1
      : String(total.bytes).length;

  for (const result of results) {
    console.log(formatRow(result, result.name, width));
  }

  if (results.length > 1) {
    console.log(formatRow(total, "total", width));
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
