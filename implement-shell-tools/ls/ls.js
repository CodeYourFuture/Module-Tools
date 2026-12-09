#!/bin/nodejs

const fs = require("fs");
const SPACE = " ";
const TAB = "  ";
const NEWLINE = "\n";
const PADDING_AMOUNT = 6;

// this function is meant to separate usable arguments
// and the input(filePath) for the program
function parseArgs() {
  const params = process.argv;

  // only one filder or file per line
  let onePerLine = false;
  let all = false;
  let recursive = false;
  let filePaths = [];

  for (let i = 2; i < params.length; i++) {
    if (params[i] === "-1") {
      onePerLine = true;
    } else if (params[i] === "-a" || params[i] === "--all") {
      all = true;
    } else if (params[i] === "-R" || params[i] === "--recursive") {
      recursive = true;
    } else {
      filePaths.push(params[i]);
    }
  }

  return { onePerLine, all, filePaths, recursive };
}

function main() {
  const options = parseArgs();

  if (options.filePaths.length === 0) {
    options.filePaths[0] = ".";
  }

  options.filePaths.forEach((filePath) => {
    // print current dir for each dir to
    // not cause confusion

    if (options.filePaths.length > 1 || options.recursive) {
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

      // add current and back dirs just like ls does
      if (options.all) {
        toPrint += "./" + TAB;
        toPrint += "../" + TAB;
      }

      contents.forEach((i) => {
        // add slash if folder
        let addSlash = i.isFile() ? "" : "/";

        let suffix =
          options.onePerLine || (options.recursive && i.isDirectory())
            ? NEWLINE
            : TAB;

        // Recursive stuff
        let prefix = "";

        if (options.recursive && i.isDirectory()) {
          addSlash += ":";
          prefix = NEWLINE + i.path + "/";
        }

        const firstChar = i.name.charAt(0);
        if (options.all || (!options.all && firstChar !== ".")) {
          toPrint += prefix + i.name + addSlash + suffix;
        }
      });

      process.stdout.write(toPrint + NEWLINE);
    } else {
      console.log(filePath);
    }
  });
}

main();
