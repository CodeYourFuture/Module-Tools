#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const TAB = "\t";
const NEWLINE = "\n";
const PADDING_AMOUNT = 6;
const SPACE = " ";

// this function is meant to separate usable arguments
// and the input(filePath) for the program
function parseArgs(argv = process.argv) {
  const program = new Command();
  program
    .option("-n, --number", "number all output lines")
    .option("-b, --number-nonblank", "number nonblank output lines")
    .argument("[filePaths...]")
    .parse(argv);

  const { number = false, numberNonblank = false } = program.opts();
  return {
    number: number && !numberNonblank,
    numberNonblank,
    filePaths: program.args,
  };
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

if (require.main === module) {
  main();
}
