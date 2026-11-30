import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("[path]", "Path to list", ".")
  .name("ls")
  .description(
    "List information about the FILEs (the current directory by default).",
  )
  .option("-1, --one", "List one file per line")
  .option("-a, --all", "Do not ignore entries starting with .");

program.parse();

const path = program.args.length ? program.args : ".";
const { one, all } = program.opts();
console.log(path, one, all);
