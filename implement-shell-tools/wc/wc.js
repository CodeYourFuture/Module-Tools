#!/bin/nodejs

const fs = require("fs");

// this function is meant to separate usable arguments
// and the input(filePath) for the program
function parseArgs() {
  const params = process.argv;

  let countLines = false;
  let countWords = false;
  let countBytes = false;

  let filePaths = [];

  for (let i = 2; i < params.length; i++) {
    if (params[i] === "-l" || params[i] === "--lines") {
      countLines = true;
    } else if (params[i] === "-w" || params[i] === "--words") {
      countWords = true;
    } else if (params[i] === "-c" || params[i] === "--bytes") {
      countBytes = true;
    } else {
      filePaths.push(params[i]);
    }
  }

  if (countLines === false && countWords === false && countBytes === false) {
    countLines = true;
    countWords = true;
    countBytes = true;
  }

  return { countLines, countWords, countBytes, filePaths };
}

function main() {
  const options = parseArgs();

  if (options.filePaths.length === 0) {
    console.error("No file provided. Please provide a file to read.");
    return 1;
  }

  const files = [];
  let hadError = false;

  options.filePaths.forEach((filePath) => {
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
      files.push({
        filePath,
        lines: data.toString().split("\n").length - 1,
        words: data.toString("utf8").split(/\s+/).filter(Boolean).length,
        bytes: data.length,
      });
    } catch (err) {
      console.error("Error opening file:", err.message);
      hadError = true;
    }
  });

  const columns = [];
  if (options.countLines) columns.push("lines");
  if (options.countWords) columns.push("words");
  if (options.countBytes) columns.push("bytes");

  const rows = [...files];
  if (options.filePaths.length > 1 && files.length > 0) {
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
