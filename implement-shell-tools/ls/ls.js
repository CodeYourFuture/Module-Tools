import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("[paths...]", "Paths to list files.", ["."])
  .name("ls")
  .description(
    "List information about the FILEs (the current directory by default).",
  )
  .option("-1, --one", "List one file per line")
  .option("-a, --all", "Do not ignore entries starting with .");

program.parse();

const paths = program.args.length ? program.args : ["."];
const { one, all } = program.opts();

const sortNames = (a, b) =>
  a.localeCompare(b, undefined, { ignorePunctuation: true });

async function main() {
  const files = [];
  const dirs = [];

  for (const p of paths) {
    const stats = await fs.stat(p);
    if (stats.isDirectory()) {
      dirs.push(p);
    } else {
      files.push(p);
    }
  }

  files.sort(sortNames);
  dirs.sort(sortNames);

  const sep = one ? "\n" : "  ";

  if (files.length > 0) {
    console.log(files.join(sep));
  }

  for (let i = 0; i < dirs.length; i++) {
    const dir = dirs[i];

    if (files.length > 0 || i > 0) {
      console.log();
    }

    if (paths.length > 1) {
      console.log(`${dir}:`);
    }

    let fileNames = await fs.readdir(dir);
    if (all) {
      fileNames.unshift(".", "..");
    } else {
      fileNames = fileNames.filter((name) => !name.startsWith("."));
    }
    fileNames.sort(sortNames);

    if (fileNames.length > 0) {
      console.log(fileNames.join(sep));
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
