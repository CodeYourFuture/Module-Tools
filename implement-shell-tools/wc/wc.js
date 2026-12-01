import { readFile } from "node:fs/promises";
import { parseArgs } from "node:util";

function count(contents) {
  const text = contents.toString("utf8");

  return {
    lines: (text.match(/\n/g) ?? []).length,
    words: (text.match(/\S+/g) ?? []).length,
    bytes: contents.length,
  };
}

async function main() {
  const { values, positionals: files } = parseArgs({
    options: {
      lines: { type: "boolean", short: "l" },
      words: { type: "boolean", short: "w" },
      bytes: { type: "boolean", short: "c" },
    },
    allowPositionals: true,
  });

  const showAll = !values.lines && !values.words && !values.bytes;
  const totals = { lines: 0, words: 0, bytes: 0 };

  function printCounts(counts, label) {
    const columns = [];

    if (showAll || values.lines) columns.push(counts.lines);
    if (showAll || values.words) columns.push(counts.words);
    if (showAll || values.bytes) columns.push(counts.bytes);

    const formattedCounts = columns
      .map((number) => String(number).padStart(8))
      .join("");

    console.log(`${formattedCounts} ${label}`);
  }

  for (const file of files) {
    const contents = await readFile(file);
    const counts = count(contents);

    printCounts(counts, file);

    totals.lines += counts.lines;
    totals.words += counts.words;
    totals.bytes += counts.bytes;
  }

  if (files.length > 1) {
    printCounts(totals, "total");
  }
}

main().catch((error) => {
  console.error(`wc: ${error.message}`);
  process.exitCode = 1;
});
