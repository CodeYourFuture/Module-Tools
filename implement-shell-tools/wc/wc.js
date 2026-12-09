#!/bin/nodejs

const fs = require("fs");
const SPACE = " ";
const TAB = "  ";
const NEWLINE = "\n";
const PADDING_AMOUNT = 6;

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

  options.filePaths.forEach((filePath) => {
    // Print newline, word, and byte counts for each FILE
    let lines = 0;
    let words = 0;
    let bytes = 0;

    const isDir = fs.statSync(filePath).isDirectory();

    if (isDir) {
      console.error(
        "Unable to provide information, because directory path supplied at  \n ",
        filePath,
      );
      return 1;
    }

    fs.readFile(filePath, "utf8", function (err, data) {
      if (err) {
        return console.error("Error opening file:", err);
      }
      data = data.trimEnd();

      // count lines
      const line_split = data.split(NEWLINE);
      line_split.forEach((line) => {
        lines += 1;
      });

      // count words
      const word_split = data.split(SPACE || NEWLINE);
      word_split.forEach((word) => {
        words += 1;
      });

      // count bytes
      // +1 because newline doesnt count so we have to shift it
      bytes = new Blob([data]).size + 1;

      let toPrint = "";

      if (options.countLines) {
        toPrint += " " + lines;
      }
      if (options.countWords) {
        toPrint += " " + words;
      }
      if (options.countBytes) {
        toPrint += " " + bytes;
      }

      toPrint += " " + filePath;

      console.log(toPrint);
    });
  });
}

main();
