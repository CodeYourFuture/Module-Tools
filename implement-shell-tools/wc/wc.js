import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .name("wc")
  .description("Count lines, words and bytes in a file")
  .argument("<paths...>", "The file to count");

program.parse();

const paths = program.args;
let totalLines = 0;
let totalWords = 0;
let totalBytes = 0;
const result = [];

for (const path of paths) {
  const content = await fs.readFile(path, "utf-8");
  const lines = content.split("\n").length - 1;
  totalLines += lines;
  const words = content.split(/\s+/).filter((word) => word !== "").length;
  totalWords += words;
  const bytes = Buffer.byteLength(content);
  totalBytes += bytes;
  result.push([lines, words, bytes, path]);
}
const width = String(totalBytes).length;

result.forEach((file) => {
  console.log(
    `${String(file[0]).padStart(width)} ${String(file[1]).padStart(width)} ${String(file[2]).padStart(width)} ${file[3]}`,
  );
});
if (result.length !== 1) {
  console.log(
    `${String(totalLines).padStart(width)} ${String(totalWords).padStart(width)} ${String(totalBytes).padStart(width)} total`,
  );
}
