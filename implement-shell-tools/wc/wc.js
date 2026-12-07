import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .name("wc")
  .description("Count lines, words and bytes in a file")
  .argument("<path>", "The file to count");

program.parse();

const path = program.args[0];
const content = await fs.readFile(path, "utf-8");

const lines = content.split("\n").length - 1;
const words = content.split(/\s+/).filter((word) => word !== "").length;
const bytes = Buffer.byteLength(content);

const width = String(bytes).length;

console.log(
  `${String(lines).padStart(width)} ${String(words).padStart(width)} ${String(bytes).padStart(width)} ${path}`
);
