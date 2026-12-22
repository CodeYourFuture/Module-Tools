#!/bin/nodejs

const fs = require("fs");
const { Command } = require("commander");
const TAB = "\t";
const NEWLINE = "\n";

function main() {
  const program = new Command();
  program
    .option("-1", "list one entry per line")
    .option("-a, --all", "include entries starting with .")
    .option("-R, --recursive", "list subdirectories recursively")
    .option("-p", "append / indicator to directories")
    .argument("[paths...]");
  program.parse(process.argv);

  const options = program.opts();

  const filePaths = program.args.length === 0 ? ["."] : program.args;

  filePaths.forEach((filePath) => {
    // print current dir for each dir to
    // not cause confusion

    if (filePaths.length > 1 || options.recursive) {
      console.log(filePath + ":");
    }

    const isDir = fs.statSync(filePath).isDirectory();
    // if its a dir we open and print contents
    if (isDir) {
      const contents = fs.readdirSync(filePath, {
        withFileTypes: true,
        recursive: options.recursive,
      });

      let toPrint = "";

      contents.forEach((i) => {
        // add slash if folder

        let addSlash = "";
        if (i.isDirectory() && options.p) {
          addSlash = "/";
        }

        let suffix =
          options["1"] || (options.recursive && i.isDirectory())
            ? NEWLINE
            : TAB;

        // Recursive stuff
        let prefix = "";

        if (options.recursive && i.isDirectory()) {
          addSlash += ":";
          prefix = NEWLINE + i.path + "/";
        }

        const firstChar = i.name.charAt(0);
        if (options.all || firstChar !== ".") {
          toPrint += prefix + i.name + addSlash + suffix;
        }
      });

      process.stdout.write(toPrint + NEWLINE);
    } else {
      console.log(filePath);
    }
  });
}

return main();
