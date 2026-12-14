#!/bin/nodejs

const fs = require("fs");
const TAB = "\t";
const NEWLINE = "\n";
const PADDING_AMOUNT = 6;
const SPACE = " ";

// this function is meant to separate usable arguments
// and the input(filePath) for the program
function parseArgs() {
  const params = process.argv;

  // adds numbers to output
  let number = false;
  // adds numbers skipping blank lines
  // overrides "number"
  let numberNonblank = false;
  let filePaths = [];

  for (let i = 2; i < params.length; i++) {
    if (params[i] === "-n" || params[i] === "--number") {
      // check if numberNonblank is already set
      if (numberNonblank === false) {
        number = true;
      }
    } else if (params[i] === "-b" || params[i] === "--number-nonblank") {
      numberNonblank = true;
      number = false;
    } else {
      filePaths.push(params[i]);
    }
  }

  return { number, numberNonblank, filePaths };
}

function numberedPrint(lines, options, lineIndex) {
  lines.forEach((line) => {
    let output = "";

    if (options.number || (options.numberNonblank && line !== "")) {
      output += lineIndex + " ";
      lineIndex += 1;
    }

    output += line;

    console.log(output);
  });
}

function main() {
  const options = parseArgs();

  if (options.filePaths.length === 0) {
    console.error("No file provided. Please provide a file to read.");
    return 1;
  }

  let lineIndex = 1;
  options.filePaths.forEach((filePath) => {
    fs.readFile(filePath, "utf8", function (err, data) {
      if (err) {
        return console.error("Error opening file:", err);
      }
      data = data.trimEnd();

      lines = data.split(NEWLINE);
      numberedPrint(lines, options, lineIndex);
    });
  });
}

return main();
