#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const util = require("node:util");
const { log } = require("node:console");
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

function numberedPrint(lines, options, lineIndex, endsWithNewline) {
  let output = "";

  for (const line of lines) {
    if (options.number || (options.numberNonblank && line !== "")) {
      output += String(lineIndex).padStart(PADDING_AMOUNT, " ") + TAB;
      lineIndex += 1;
    }

    output += line + NEWLINE;
  }

  if (!endsWithNewline) {
    output = output.slice(0, -1);
  }
  process.stdout.write(output);

  return lineIndex;
}

function errorReason(error) {
  const entry = util.getSystemErrorMap().get(error.errno);
  if (!entry) return error.message;

  const [code, description] = entry;
  if (code === "EISDIR") return "Is a directory";

  return description[0].toUpperCase() + description.slice(1);
}

function main() {
  const options = parseArgs();

  if (options.filePaths.length === 0) {
    console.error("No file provided. Please provide a file to read.");
    return 1;
  }

  let lineIndex = 1;

  for (const filePath of options.filePaths) {
    try {
      const data = fs.readFileSync(filePath, "utf8");
      const lines = data.split(NEWLINE);

      const endsWithNewline = lines.at(-1) === "";
      if (endsWithNewline) {
        lines.pop();
      }

      lineIndex = numberedPrint(lines, options, lineIndex, endsWithNewline);
    } catch (error) {
      console.error(`cat: ${filePath}: ${errorReason(error)}`);
      process.exitCode = 1;
      continue;
    }
  }
}
if (require.main === module) {
  main();
}
