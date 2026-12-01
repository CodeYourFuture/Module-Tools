import { readFile } from "node:fs/promises";
import { parseArgs } from "node:util";

async function main() {
  const { values, positionals: files } = parseArgs({
    options: {
      number: { type: "boolean", short: "n" },
      numberNonBlank: { type: "boolean", short: "b" },
    },
    allowPositionals: true,
  });

  for (const file of files) {
    try {
      const contents = await readFile(file);

      if (!values.number && !values.numberNonBlank) {
        process.stdout.write(contents);
        continue;
      }

      const lines = contents.toString("utf8").match(/[^\n]*\n|[^\n]+$/g) ?? [];
      let lineNumber = 1;

      for (const line of lines) {
        if (values.numberNonBlank && line === "\n") {
          process.stdout.write(line);
          continue;
        }

        const number = String(lineNumber).padStart(6);
        process.stdout.write(`${number}\t${line}`);
        lineNumber += 1;
      }
    } catch (error) {
      console.error(`cat: ${error.message}`);
      process.exitCode = 1;
    }
  }
}

main().catch((error) => {
  console.error(`cat: ${error.message}`);
  process.exitCode = 1;
});
