import process from "node:process";
import { promises as fs } from "node:fs";

const files = process.argv.slice(2);

for (const file of files) {
  const text = await fs.readFile(file, "utf-8");
  process.stdout.write(text);
}