#!/bin/nodejs

const fs = require("fs");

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
      number = true;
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
  const filePath = process.argv[2];
  const params = process.argv;

  const result = parseArgs(params);

  console.log(result);

  // fs.readFile(filePath, "utf8", function (err, data) {
  //   if (err) {
  //     return console.error("Error opening file:", err);
  //   }
  //   console.log(data.trimEnd());
  // });
}

main();
