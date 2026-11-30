#!/bin/nodejs

const fs = require("fs");

const TAB = "  ";
const NEWLINE = "\n";

// this function is meant to separate usable arguments
// and the input(filePath) for the program
function parseArgs(params) {
  // adds numbers to output
  let number = false;
  // adds numbers skipping blank lines
  // overrides "number"
  let numberNonblank = false;
  let filePath = null;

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
      filePath = params[i];
    }
  }

  return { number, numberNonblank, filePath };
}

function main() {
  const params = process.argv;
  const options = parseArgs(params);

  if (!options.filePath) {
    console.error("No file provided. Please provide a file to read.");
    return 1;
  }

  fs.readFile(options.filePath, "utf8", function (err, data) {
    if (err) {
      return console.error("Error opening file:", err);
    }
    data = data.trimEnd();

    if (options.number || options.numberNonblank) {
      lines = data.split(NEWLINE);

      let index = 1;
      lines.forEach((line) => {
        // ok this is unreasonably hard to understand for me but:
        // you check that the line is not empty and that the
        // "number-non-blank" is enabled
        // or
        // check whether the "number" option is enabled
        // and then print the line no matter what even if it's empty

        if ((line && options.numberNonblank) || options.number) {
          console.log(TAB + TAB + index + TAB + line);
          index += 1;
        }
      });
    } else {
      console.log(data);
    }
  });
}

main();
