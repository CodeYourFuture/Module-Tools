import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const showAll = args.includes("-a");
const onePerLine = args.includes("-1") || !process.stdout.isTTY;

let paths = args.filter((arg) => !arg.startsWith("-"));
if (paths.length === 0) {
  paths = ["."];
}

function sortNames(list) {
  return list.sort((a, b) => a.localeCompare(b));
}

function printNames(list) {
  if (onePerLine) {
    for (const name of list) {
      process.stdout.write(name + "\n");
    }
  } else {
    process.stdout.write(list.join("\t") + "\n");
  }
}

const missing = [];
const files = [];
const folders = [];
for (const path of paths) {
  try {
    const info = await fs.stat(path);
    if (info.isDirectory()) {
      folders.push(path);
    } else {
      files.push(path);
    }
  } catch (error) {
    missing.push(path);
  }
}

for (const path of sortNames(missing)) {
  process.stderr.write(`ls: ${path}: No such file or directory\n`);
  process.exitCode = 1;
}

if (files.length > 0) {
  printNames(sortNames(files));
}

let printedSomething = files.length > 0;
for (const folder of sortNames(folders)) {
  if (printedSomething) {
    process.stdout.write("\n");
  }
  if (paths.length > 1) {
    process.stdout.write(folder + ":\n");
  }

  const names = sortNames(await fs.readdir(folder));
  if (showAll) {
    printNames([".", "..", ...names]);
  } else {
    printNames(names.filter((name) => !name.startsWith(".")));
  }
  printedSomething = true;
}
