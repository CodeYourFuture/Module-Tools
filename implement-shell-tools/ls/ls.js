import { readdir, stat } from "node:fs/promises";
import { parseArgs } from "node:util";

function printEntries(entries, onePerLine) {
  if (entries.length === 0) return;

  if (onePerLine || !process.stdout.isTTY) {
    console.log(entries.join("\n"));
    return;
  }

  const longestName = Math.max(...entries.map((entry) => entry.length));
  const columnWidth = Math.ceil((longestName + 1) / 8) * 8;
  const columns = Math.max(1, Math.floor(process.stdout.columns / columnWidth));
  const rows = Math.ceil(entries.length / columns);

  for (let row = 0; row < rows; row += 1) {
    let line = "";

    for (let index = row; index < entries.length; index += rows) {
      const entry = entries[index];
      line += entry;

      if (index + rows < entries.length) {
        const tabs = Math.ceil((columnWidth - entry.length) / 8);
        line += "\t".repeat(tabs);
      }
    }

    console.log(line);
  }
}

async function main() {
  const { values, positionals } = parseArgs({
    options: {
      "one-per-line": { type: "boolean", short: "1" },
      all: { type: "boolean", short: "a" },
    },
    allowPositionals: true,
  });

  const paths = positionals.length === 0 ? ["."] : positionals;
  const files = [];
  const directories = [];

  for (const path of [...paths].sort()) {
    const info = await stat(path);

    if (info.isDirectory()) {
      directories.push(path);
    } else {
      files.push(path);
    }
  }

  const onePerLine = values["one-per-line"];
  printEntries(files, onePerLine);

  for (const [index, directory] of directories.entries()) {
    if (files.length > 0 || index > 0) console.log("");
    if (paths.length > 1) console.log(`${directory}:`);

    const names = await readdir(directory);
    const entries = values.all
      ? [".", "..", ...names]
      : names.filter((name) => !name.startsWith("."));

    printEntries(entries.sort(), onePerLine);
  }
}

main().catch((error) => {
  console.error(`ls: ${error.message}`);
  process.exitCode = 1;
});
