// A simple version of the `cat` command.
// Prints one or more files, and can number the lines.
// Usage: node cat.js [-n] [-b]  <files...>

// Bring in process, to print with process.stdout.write().
// Unlike console.log(), it does not add a new line at the end.
import process from "node:process";

// Bring in program from the commander library.
import { program } from "commander";

// Bring in the file tools from NodeJS, and call them fs.
import { promises as fs } from "node:fs";

program
  .name("cat")
  .description("Prints one or more files, and can number the lines.")
  // The user must give 1 or more files (... = many).
  .argument("<files...>", "The files to print")
  .option("-n, --number", "Number every line")
  .option("-b, --number-nonblank", "Number non empty lines");

// Read what the user typed, and sort it into files and flags.
program.parse();

const filePaths = program.args;
const options = program.opts();

let lineNumber = 1;
let content;

for (const filePath of filePaths) {
  // Try to read the file. If it doesn't exist, print an error like the real cat, and go to the next file.
  try {
    content = await fs.readFile(filePath, "utf-8");
  } catch {
    console.error(`cat: ${filePath}: No such file or directory`);
    process.exitCode = 1;
    continue;
  }

  const linesForOneFile = content.split("\n");

  // If the file ends with a newline, split gives an extra "" at the end: remove it.
  if (linesForOneFile.at(-1) === "") {
    linesForOneFile.pop();
  }

  linesForOneFile.forEach((line) => {
    if (options.numberNonblank && line === "") {
      // -b and empty line: print a newline with no number in front.
      process.stdout.write(`\n`);
    } else if (options.numberNonblank || options.number) {
      // -b or -n: number the line. (-b wins over -n.)
      process.stdout.write(`${String(lineNumber).padStart(6)}\t${line}\n`);
      lineNumber++;
    } else {
      // no flag: print the line
      process.stdout.write(`${line}\n`);
    }
  });
}
