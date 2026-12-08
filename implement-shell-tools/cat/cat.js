import { createReadStream } from "node:fs";
import { readFile } from "node:fs/promises";
import { pipeline } from "node:stream/promises";
import { parseArgs } from "node:util";

async function main() {
  const { values, positionals: files } = parseArgs({
    options: {
      number: { type: "boolean", short: "n" },
      numberNonBlank: { type: "boolean", short: "b" },
    },
    allowPositionals: true,
  });

  let lineNumber = 1;
  let atLineStart = true;

  for (const file of files) {
    try {
      if (!values.number && !values.numberNonBlank) {
        await pipeline(createReadStream(file), process.stdout, { end: false });
        continue;
      }

      const contents = await readFile(file);
      const lines = contents.toString("utf8").match(/[^\n]*\n|[^\n]+$/g) ?? [];

      for (const line of lines) {
        const skipBlankLine = values.numberNonBlank && line === "\n";

        if (atLineStart && !skipBlankLine) {
          const number = String(lineNumber).padStart(6);
          process.stdout.write(`${number}\t`);
          lineNumber += 1;
        }

        process.stdout.write(line);
        atLineStart = line.endsWith("\n");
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
