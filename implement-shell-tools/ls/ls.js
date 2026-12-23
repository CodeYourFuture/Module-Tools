#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const util = require("node:util");
const TAB = "\t";
const NEWLINE = "\n";
const SPACE = " ";

function errorReason(error) {
  const entry = util.getSystemErrorMap().get(error.errno);
  if (!entry) return error.message;

  const [code, description] = entry;
  if (code === "EISDIR") return "Is a directory";

  return description[0].toUpperCase() + description.slice(1);
}

function prettyPrint(contents, options) {
  let toPrint = "";

  for (const i of contents) {
    // add slash if folder
    let addSlash = "";
    if (i.isDirectory() && options.p) {
      addSlash = "/";
    }

    if (!i.name.startsWith(".") || options.all) {
      toPrint += i.name + addSlash + SPACE;
    }

    if (options["1"]) {
      toPrint += NEWLINE;
    }
  }

  if (options["1"]) {
    toPrint = toPrint.slice(0, -1);
  }

  if (options.all && options.p) {
    toPrint = "./" + SPACE + "../" + SPACE + toPrint;
  } else if (options.all) {
    toPrint = "." + SPACE + ".." + SPACE + toPrint;
  }

  process.stdout.write(toPrint + NEWLINE);
}

function main() {
  const program = new Command();
  program
    .option("-1", "list one entry per line")
    .option("-a, --all", "include entries starting with .")
    .option("-p", "append / indicator to directories")
    .argument("[paths...]");
  program.parse(process.argv);

  const options = program.opts();

  const filePaths = program.args.length === 0 ? ["."] : program.args;

  const files = [];
  const dirs = [];

  // pass 1: sort paths into groups
  for (const filePath of filePaths) {
    try {
      if (fs.statSync(filePath).isDirectory()) {
        dirs.push(filePath);
      } else {
        files.push(filePath);
      }
    } catch (error) {
      console.error(`ls: ${filePath}: ${errorReason(error)}`);
      process.exitCode = 1;
    }
  }

  // pass 2: files
  if (files.length > 0) {
    const separator = options["1"] ? NEWLINE : SPACE;
    process.stdout.write(files.join(separator) + NEWLINE);
  }

  // pass 3: directories
  let needsBlankLine = files.length > 0;

  for (const dir of dirs) {
    try {
      const contents = fs.readdirSync(dir, { withFileTypes: true });

      if (needsBlankLine) console.log();
      if (filePaths.length > 1) console.log(dir + ":");

      prettyPrint(contents, options);
      needsBlankLine = true;
    } catch (error) {
      console.error(`ls: ${dir}: ${errorReason(error)}`);
      process.exitCode = 1;
    }
  }
}

return main();
