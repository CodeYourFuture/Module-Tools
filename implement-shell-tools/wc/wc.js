#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");

function main() {
  const program = new Command();
  program
    .option("-l, --lines", "count lines")
    .option("-w, --words", "count words")
    .option("-c, --bytes", "count bytes")
    .argument("[files...]");
  program.parse(process.argv);

  const options = program.opts();
  const filePaths = program.args;

  if (filePaths.length === 0) {
    console.error("No file provided. Please provide a file to read.");
    return 1;
  }

  if (!options.lines && !options.words && !options.bytes) {
    options.lines = true;
    options.words = true;
    options.bytes = true;
  }

  const files = [];
  let hadError = false;

  filePaths.forEach((filePath) => {
    try {
      if (fs.statSync(filePath).isDirectory()) {
        console.error(
          "Unable to provide information, because directory path supplied at",
          filePath,
        );
        hadError = true;
        return;
      }

      const data = fs.readFileSync(filePath);
      const text = data.toString("utf8");
      files.push({
        filePath,
        lines: text.split("\n").length - 1,
        words: text.split(/\s+/).filter(Boolean).length,
        bytes: data.length,
      });
    } catch (err) {
      console.error("Error opening file:", err.message);
      hadError = true;
    }
  });

  const columns = [];
  if (options.lines) columns.push("lines");
  if (options.words) columns.push("words");
  if (options.bytes) columns.push("bytes");

  const rows = [...files];
  if (filePaths.length > 1 && files.length > 0) {
    rows.push({
      filePath: "total",
      lines: files.reduce((sum, file) => sum + file.lines, 0),
      words: files.reduce((sum, file) => sum + file.words, 0),
      bytes: files.reduce((sum, file) => sum + file.bytes, 0),
    });
  }

  const widths = columns.map((column) =>
    Math.max(...rows.map((row) => String(row[column]).length)),
  );

  rows.forEach((row) => {
    const counts = columns
      .map((column, index) => String(row[column]).padStart(widths[index] + 1))
      .join("");
    console.log(`${counts} ${row.filePath}`);
  });

  return hadError ? 1 : 0;
}

process.exitCode = main();
