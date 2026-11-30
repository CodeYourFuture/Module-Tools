#!/bin/nodejs

const fs = require("fs");
const TAB = "  ";
const NEWLINE = "\n";
const PADDING_AMOUNT = 6;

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

      if (options.number || options.numberNonblank) {
        lines = data.split(NEWLINE);

        lines.forEach((line) => {
          // ok this is unreasonably hard to understand for me but:
          // you check that the line is not empty and that the
          // "number-non-blank" is enabled
          // or
          // check whether the "number" option is enabled
          // and then print the line no matter what even if it's empty
          if ((line && options.numberNonblank) || options.number) {
            // add padding at the left of the lineIndex
            // then one TAB and the line itself
            console.log(
              lineIndex.toString().padStart(PADDING_AMOUNT, " ") + TAB + line,
            );
            lineIndex += 1;
          }
        });
      } else {
        console.log(data);
      }
    });
  });
}

main();
