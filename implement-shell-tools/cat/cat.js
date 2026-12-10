// Bring in process from NodeJS, to write to the terminal (stdout).
import process from "node:process";

// Bring in program from the commander library.
import { program } from "commander";

// Bring in the file tools from NodeJS, and call them fs.
import { promises as fs } from "node:fs";

program
  .name("cat")
  .description(
    "Print, number every line, number non empty lines for one or multiple files",
  )
  // The user must give 1 or more files (... = many).
  .argument("<files...>", "The files to print")
  .option("-n, --number", "Number every line")
  .option("-b, --number-nonblank", "Number non empty lines");

// Read what the user typed, and sort it into files and flags.
program.parse();

const filePaths = program.args;

// Read each file and print it, one after the other.
for (const filePath of filePaths) {
  const content = await fs.readFile(filePath, "utf-8");
  process.stdout.write(content);
}
