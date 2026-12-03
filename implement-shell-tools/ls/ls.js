import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const folder = args.filter((arg) => arg !== "-1")[0] ?? ".";

const names = await fs.readdir(folder);
const visible = names.filter((name) => !name.startsWith(".")).sort((a, b) => a.localeCompare(b));

for (const name of visible) {
  process.stdout.write(name + "\n");
}