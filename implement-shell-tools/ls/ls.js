#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const { log } = require("console");
const TAB = "\t";
const NEWLINE = "\n";
const SPACE = " ";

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

  filePaths.forEach((filePath) => {
    // print current dir for each dir to
    // not cause confusion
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
  });
}

return main();
