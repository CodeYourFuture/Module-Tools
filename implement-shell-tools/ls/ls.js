import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .name("ls")
  .description("Lists files or folders")
  .argument("[paths...]", "The files or folders to list")
  .option("-1", "List one file per line")
  .option("-a, --all", "Show hidden files too");

program.parse();

let paths = program.args;
if (paths.length === 0) {
  paths = ["."];
}

const options = program.opts();

const files = [];
const folders = [];
function sortNames(names) {
  names.sort((a, b) => {
    if (a.startsWith(".")) a = a.slice(1);
    if (b.startsWith(".")) b = b.slice(1);
    return a.localeCompare(b);
  });
}
sortNames(paths);

let pathInfo;
for (const path of paths) {
  try {
    pathInfo = await fs.stat(path);
  } catch {
    console.error(`ls: cannot access '${path}': No such file or directory`);
    process.exitCode = 1;
    continue;
  }

  if (pathInfo.isFile()) {
    files.push(path);
  } else {
    folders.push(path);
  }
}

// 1. Print the files (only if there are files)
if (files.length > 0) {
  if (options["1"]) {
    files.forEach((file) => {
      console.log(file);
    });
  } else {
    console.log(files.join("  "));
  }
}

// Empty line between files and folders (only if we have both)
if (files.length > 0 && folders.length > 0) {
  console.log();
}

// 2. Print each folder
for (const folder of folders) {
  // Title only when the user typed more than one path
  if (paths.length > 1) {
    console.log(folder + ":");
  }

  const folderContents = await fs.readdir(folder, "utf-8");

  // Sort like the real ls: ignore the dot at the start
  sortNames(folderContents);

  let visibleNames;

  if (options.all) {
    folderContents.unshift(".", "..");
    visibleNames = folderContents; // -a → all names
  } else {
    visibleNames = folderContents.filter((name) => {
      return !name.startsWith("."); // keep only names without "."
    });
  }

  // Print: one per line with -1, otherwise side by side
  if (options["1"]) {
    visibleNames.forEach((name) => {
      console.log(name);
    });
  } else {
    console.log(visibleNames.join("  "));
  }
}
