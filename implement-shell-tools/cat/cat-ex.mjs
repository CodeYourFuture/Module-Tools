#!/usr/bin/env node
import { readFileSync } from "node:fs";

const args = process.argv.slice(2);
const files = args.filter((arg) => !arg.startsWith("-"));
const numberAll = args.includes("-n");
const numberNonBlank = args.includes("-b");

let lineNumber = 1;

for (const file of files) {
  let content;

  try {
    content = readFileSync(file, "utf-8");
  } catch {
    console.error("cat: " + file + ": No such file or directory");
    process.exitCode = 1;
    continue;
  }

  const lines = content.split("\n");

  if (lines[lines.length - 1] === "") {
    lines.pop();
  }

  for (const line of lines) {
    let shouldNumber = numberAll;

    if (numberNonBlank) {
      shouldNumber = line !== "";
    }

    if (shouldNumber) {
      console.log(String(lineNumber).padStart(6) + "\t" + line);
      lineNumber++;
    } else {
      console.log(line);
    }
  }
}
