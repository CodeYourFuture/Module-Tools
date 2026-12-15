#!/usr/bin/env node
import fs from "node:fs";

const args = process.argv.slice(2);
const flags = args.filter((arg) => arg.startsWith("-")).join("");
const showAll = flags.includes("a");
const oneColumn = flags.includes("1");
const paths = args.filter((arg) => !arg.startsWith("-"));

if (paths.length === 0) {
  paths.push(".");
}

function print(names) {
  if (oneColumn) {
    for (const name of names) {
      console.log(name);
    }
  } else {
    let line = "";
    for (const name of names) {
      line += name.padEnd(20);
    }
    console.log(line);
  }
}

const files = [];
const folders = [];

for (const path of paths) {
  try {
    fs.readdirSync(path);
    folders.push(path);
  } catch (error) {
    if (error.code === "ENOTDIR") {
      files.push(path);
    } else {
      console.error("ls: " + path + ": No such file or directory");
      process.exitCode = 1;
    }
  }
}

if (files.length > 0) {
  print(files);
}

let needBlankLine = files.length > 0;

for (const folder of folders) {
  if (paths.length > 1) {
    if (needBlankLine) {
      console.log("");
    }
    console.log(folder + ":");
  }
  needBlankLine = true;

  let names = fs.readdirSync(folder);

  if (showAll) {
    names.push(".", "..");
  } else {
    names = names.filter((name) => !name.startsWith("."));
  }

  names.sort();
  print(names);
}
