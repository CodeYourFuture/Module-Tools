import { program } from "commander";
import { createReadStream } from "node:fs";
import { once } from "node:events";

program
  .argument("<files...>", "List of files to concatenate")
  .name("cat")
  .description("Concatenate FILE(s) to standard output.")
  .option("-n", "Number all input lines")
  .option("-b", "Number non-blank input lines");

program.parse();

const files = program.args;
const { n, b } = program.opts();

async function writeChunk(data) {
  if (!process.stdout.write(data)) {
    await once(process.stdout, "drain");
  }
}

async function main() {
  if (!n && !b) {
    for (const file of files) {
      const stream = createReadStream(file);
      for await (const chunk of stream) {
        await writeChunk(chunk);
      }
    }
    return;
  }

  let lineNumber = 1;
  let atLineStart = true;

  for (const file of files) {
    const stream = createReadStream(file, { encoding: "utf8" });

    for await (const chunk of stream) {
      let output = "";
      let start = 0;

      while (start < chunk.length) {
        if (atLineStart) {
          const shouldNumber = b ? chunk[start] !== "\n" : n;
          if (shouldNumber) {
            output += `${lineNumber++}\t`;
          }
          atLineStart = false;
        }

        const newlineIndex = chunk.indexOf("\n", start);
        if (newlineIndex === -1) {
          output += chunk.slice(start);
          break;
        }

        output += chunk.slice(start, newlineIndex + 1);
        start = newlineIndex + 1;
        atLineStart = true;
      }

      if (output) {
        await writeChunk(output);
      }
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
