const fs = require('node:fs');

const args = process.argv.slice(2);
const flags = args.filter(arg => /^-[lwc]+$/.test(arg)).join('');
const files = args.filter(arg => !/^-[lwc]+$/.test(arg));

// Keep the columns in wc order regardless of the order of the flags.
const columns = ['l', 'w', 'c'].filter(flag => !flags || flags.includes(flag));
const counts = [];
const totals = { l: 0, w: 0, c: 0 };

for (const file of files) {
  try {
    const contents = fs.readFileSync(file);
    let lines = 0;
    for (const byte of contents) {
      if (byte === 10) lines++;
    }
    const words = contents.toString('utf8').match(/\S+/g) ?? [];
    const count = { l: lines, w: words.length, c: contents.length };
    for (const flag of ['l', 'w', 'c']) totals[flag] += count[flag];
    counts.push({ file, count });
  } catch (error) {
    console.error('wc: ' + file + ': ' + error.code);
    process.exitCode = 1;
  }
}

// The combined byte count sets the column width for a file listing.
const width = files.length === 1 && columns.length === 1 ? 1 : String(totals.c).length;
if (files.length > 1) counts.push({ file: 'total', count: totals });

for (const { file, count } of counts) {
  const values = columns.map(flag => String(count[flag]).padStart(width));
  console.log(values.join(' ') + ' ' + file);
}
