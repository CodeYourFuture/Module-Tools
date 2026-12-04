#!/usr/bin/env node
import { readFileSync } from "node:fs";

// console.log(process.argv);
const args = process.argv.slice(2);
const files = args.filter((arg) => !arg.startsWith("-"));
const n = args.includes("-n");
const b = args.includes("-b");

let lineNumber = 1;

for (const file of files) {
  const lines = readFileSync(file, "utf-8").split("\n");

  if (lines[lines.length - 1] === "") {
    lines.pop();
  }

  for (const line of lines) {
    if (n || (b && line !== "")) {
      console.log(String(lineNumber).padEnd(4) + line);
      lineNumber++;
    } else {
      console.log(line);
    }
  }
}
