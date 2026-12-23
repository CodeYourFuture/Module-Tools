#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const { log } = require("console");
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

  for (const filePath of filePaths) {
    try {
      // print current dir for each dir to not cause confusion
      if (filePaths.length > 1) {
        console.log(filePath + ":");
      }

      const isDir = fs.statSync(filePath).isDirectory();
      // if its a dir we open and print contents
      if (isDir) {
        const contents = fs.readdirSync(filePath, {
          withFileTypes: true,
        });

        prettyPrint(contents, options);
      } else {
        console.log(filePath);
      }
    } catch (error) {
      console.error(`ls: ${filePath}: ${errorReason(error)}`);
      process.exitCode = 1;
      continue;
    }
  }
}

return main();
