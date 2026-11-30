import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("[paths...]", "Paths to list files.", ".")
  .name("ls")
  .description(
    "List information about the FILEs (the current directory by default).",
  )
  .option("-1, --one", "List one file per line")
  .option("-a, --all", "Do not ignore entries starting with .");

program.parse();

const path = program.args.length ? program.args : ".";
const { one, all } = program.opts();

async function main() {
  let fileNames = await fs.readdir(path);
  if (all) {
    fileNames.unshift(".", "..");
  } else {
    fileNames = fileNames.filter((name) => !name.startsWith("."));
  }
  console.log(fileNames.join(one ? "\n" : " "));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
