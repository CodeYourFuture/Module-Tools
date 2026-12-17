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

function reportReadError(file, err) {
  const message = err.message
    .replace(/^[A-Z]+: /, "")
    .replace(/, open '(.+)'$/, "");
  console.error(
    `cat: ${err.path ?? file}: ${message.charAt(0).toUpperCase()}${message.slice(1)}`,
  );
  process.exitCode = 1;
}

async function main() {
  if (!n && !b) {
    for (const file of files) {
      try {
        for await (const chunk of createReadStream(file)) {
          await writeChunk(chunk);
        }
      } catch (err) {
        reportReadError(file, err);
      }
    }
    return;
  }

  let lineNumber = 1;
  let atLineStart = true;

  for (const file of files) {
    try {
      for await (const chunk of createReadStream(file, { encoding: "utf8" })) {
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
    } catch (err) {
      reportReadError(file, err);
    }
  }
}

main();
