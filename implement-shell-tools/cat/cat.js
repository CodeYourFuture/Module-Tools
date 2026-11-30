import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("<files...>", "List of files to concatenate")
  .name("cat")
  .description("Concatenate FILE(s) to standard output.");

program.parse();

for (const file of program.args) {
  const data = await fs.readFile(file, "utf8");
  console.log(data);
}
