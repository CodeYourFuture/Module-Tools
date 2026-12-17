const fs = require("node:fs");

const args = process.argv.slice(2);
const showHidden = args.includes("-a");
const onePerLine = args.includes("-1") || !process.stdout.isTTY;
const operands = args.filter((arg) => arg !== "-a" && arg !== "-1");
if (operands.length === 0) operands.push(".");

function formatEntries(entries) {
  if (onePerLine || entries.length < 2) return entries.join("\n");

  const width = process.stdout.columns || 80;
  for (let columns = entries.length; columns > 1; columns--) {
    const rows = Math.ceil(entries.length / columns);
    const groups = [];
    for (let start = 0; start < entries.length; start += rows) {
      groups.push(entries.slice(start, start + rows));
    }
    const widths = groups.map((group) =>
      Math.max(...group.map((name) => name.length)),
    );
    if (
      widths.reduce((total, size) => total + size, 0) +
        2 * (groups.length - 1) >
      width
    ) {
      continue;
    }
    return Array.from({ length: rows }, (_, row) => {
      const cells = groups
        .map((group) => group[row])
        .filter((name) => name !== undefined);
      return cells
        .map((name, column) =>
          column === cells.length - 1 ? name : name.padEnd(widths[column] + 2),
        )
        .join("");
    }).join("\n");
  }
  return entries.join("\n");
}

const files = [];
const directories = [];
for (const operand of operands.sort()) {
  try {
    if (fs.statSync(operand).isDirectory()) directories.push(operand);
    else files.push(operand);
  } catch (error) {
    console.error(`ls: cannot access '${operand}': ${error.code}`);
    process.exitCode = 2;
  }
}

const sections = [];
if (files.length > 0) sections.push(formatEntries(files));

for (const directory of directories) {
  try {
    const names = fs.readdirSync(directory);
    const entries = showHidden
      ? [".", "..", ...names]
      : names.filter((name) => !name.startsWith("."));
    const listing = formatEntries(entries.sort());

    // Label directories when the listing combines more than one path.
    if (operands.length > 1) {
      sections.push(listing ? `${directory}:\n${listing}` : `${directory}:`);
    } else if (listing) {
      sections.push(listing);
    }
  } catch (error) {
    console.error(`ls: cannot open directory '${directory}': ${error.code}`);
    process.exitCode = 2;
  }
}

if (sections.length > 0) process.stdout.write(sections.join("\n\n") + "\n");
