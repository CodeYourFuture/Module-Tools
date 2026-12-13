import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .name("ls")
  .description("Lists files or folders")
  .argument("[paths...]", "The files or folders to list")
  .option("-1", "List one file per line")
  .option("-a, --all", "Show hidden files too");

program.parse();

let path = program.args[0];

if (path === undefined) {
  path = ".";
}

const options = program.opts();

// If the path is a file (not a folder), just print it and stop
const pathInfo = await fs.stat(path);

if (pathInfo.isFile()) {
  console.log(path);
  process.exit();
}

const fileFolderNames = await fs.readdir(path, "utf-8");

// Sort like the real ls: ignore the dot at the start
fileFolderNames.sort((a, b) => {
  if (a.startsWith(".")) a = a.slice(1);
  if (b.startsWith(".")) b = b.slice(1);
  return a.localeCompare(b);
});

let visibleNames;

if (options.all) {
  fileFolderNames.unshift(".", "..");
  visibleNames = fileFolderNames; // -a → all names, no filter needed
} else {
  visibleNames = fileFolderNames.filter((name) => {
    return !name.startsWith("."); //  keep only names without "."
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
