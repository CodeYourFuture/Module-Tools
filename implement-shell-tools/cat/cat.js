import { program } from "commander";
import { promises as fs } from "node:fs";

program
  .argument("<files...>", "List of files to concatenate")
  .name("cat")
  .description("Concatenate FILE(s) to standard output.")
  .option("-n", "Number all input lines")
  .option("-b", "Number non-blank input lines");

program.parse();

const files = program.args;
const { n, b } = program.opts();

async function main() {
  let catAllData = "";

  for (const file of files) {
    const data = await fs.readFile(file, "utf8");
    catAllData += data;
  }

  const endsWithNewline = catAllData.endsWith("\n");
  let dataArray = catAllData === "" ? [] : catAllData.split("\n");

  // A trailing newline produces a final empty element in the split array.
  // Drop it so it isn't numbered as a phantom line; the newline is restored
  // when the lines are joined back together.
  if (endsWithNewline) {
    dataArray.pop();
  }

  if (b) {
    let lineNumber = 1;
    dataArray = dataArray.map((line) =>
      line ? `${lineNumber++}\t${line}` : line,
    );
  } else if (n) {
    dataArray = dataArray.map((line, index) => `${index + 1}\t${line}`);
  }

  process.stdout.write(
    dataArray.join("\n") + (endsWithNewline ? "\n" : ""),
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
