// A simple version of the `wc` command.
// Counts lines, words and bytes in one or more files.
// Usage: node wc.js [-l] [-w] [-c] <files...>

import { program } from "commander";
import { promises as fs } from "node:fs";

// Set up the file arguments and the -l, -w, -c flags.
program
  .name("wc")
  .description("Count lines, words and bytes in a file or more files")
  .argument("<files...>", "The files to count")
  .option("-l, --lines", "Print the newline count")
  .option("-w, --words", "Print the word count")
  .option("-c, --bytes", "Print the bytes count");

program.parse();

const filePaths = program.args; // the file names
const options = program.opts(); // the flags, e.g. { lines: true }

// Totals for all files.
let totalLines = 0;
let totalWords = 0;
let totalBytes = 0;

// Counts for each file, printed later once we know the column width.
const allFilesData = [];
let buffer;
for (const filePath of filePaths) {
  // Read the raw bytes, then turn them into text for counting lines and words.
  try {
    buffer = await fs.readFile(filePath);
  } catch {
    console.error(`wc: ${filePath}: No such file or directory`);
    process.exitCode = 1;
    continue;
  }
  const content = buffer.toString();

  // Count the newlines (split gives one extra piece, so take 1 away).
  const lines = content.split("\n").length - 1;
  totalLines += lines;

  // Split on any whitespace and remove empty pieces.
  const words = content.split(/\s+/).filter((word) => word !== "").length;
  totalWords += words;

  // Count the bytes directly from the buffer, not from the text.
  const bytes = buffer.length;
  totalBytes += bytes;

  allFilesData.push({
    lines: lines,
    words: words,
    bytes: bytes,
    fileName: filePath,
  });
}

// No flags given: show all three counts.
if (!options.lines && !options.words && !options.bytes) {
  options.lines = true;
  options.words = true;
  options.bytes = true;
}

// Count how many flags are on.
let numberOfFlags = 0;
if (options.lines) numberOfFlags++;
if (options.words) numberOfFlags++;
if (options.bytes) numberOfFlags++;

// Column width: total bytes is the biggest number, so use its length.
let width = String(totalBytes).length;

// One file and one flag: no padding, like real wc.
if (filePaths.length === 1 && numberOfFlags === 1) width = 1;

// Build one line of output, with each number right-aligned.
function formatRow(data) {
  const columns = [];
  if (options.lines === true) {
    columns.push(String(data.lines).padStart(width));
  }
  if (options.words === true) {
    columns.push(String(data.words).padStart(width));
  }
  if (options.bytes === true) {
    columns.push(String(data.bytes).padStart(width));
  }
  columns.push(data.fileName);
  return columns.join(" ");
}

// Print a line for each file.
allFilesData.forEach((fileData) => {
  console.log(formatRow(fileData));
});

// More than one file typed: print the total line (even if some were missing).
if (filePaths.length > 1) {
  console.log(
    formatRow({
      lines: totalLines,
      words: totalWords,
      bytes: totalBytes,
      fileName: "total",
    }),
  );
}
