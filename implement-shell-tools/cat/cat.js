const fs = require("node:fs");

const args = process.argv.slice(2);
const numberNonblank = args.includes("-b");
const numberAll = args.includes("-n");
const files = args.filter((arg) => arg !== "-n" && arg !== "-b");
if (files.length === 0) files.push("-");

let lineNumber = 1;
let atLineStart = true;

for (const file of files) {
  let contents;
  try {
    contents = fs.readFileSync(file === "-" ? process.stdin.fd : file);
  } catch (error) {
    console.error(`cat: ${file}: ${error.code}`);
    process.exitCode = 1;
    continue;
  }

  if (!numberAll && !numberNonblank) {
    process.stdout.write(contents);
    continue;
  }

  let start = 0;
  while (start < contents.length) {
    const newline = contents.indexOf(10, start);
    const end = newline === -1 ? contents.length : newline + 1;
    const blank =
      newline === start || (newline === start + 1 && contents[start] === 13);

    // Keep counting across files, including when a line continues into the next file.
    if (atLineStart && (!numberNonblank || !blank)) {
      process.stdout.write(String(lineNumber).padStart(6) + "\t");
      lineNumber++;
    }

    process.stdout.write(contents.subarray(start, end));
    atLineStart = newline !== -1;
    start = end;
  }
}
