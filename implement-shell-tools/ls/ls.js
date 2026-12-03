import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const showAll = args.includes("-a");
const folder = args.filter((arg) => !arg.startsWith("-"))[0] ?? ".";

const names = await fs.readdir(folder);
const sorted = names.sort((a, b) => a.localeCompare(b));

let visible;
if (showAll) {
  visible = [".", "..", ...sorted];
} else {
  visible = sorted.filter((name) => !name.startsWith("."));
}

for (const name of visible) {
  process.stdout.write(name + "\n");
}