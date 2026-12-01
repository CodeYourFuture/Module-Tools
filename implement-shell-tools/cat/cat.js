import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const showNumbers = args.includes("-n");
const files = args.filter((arg) => arg !== "-n");

for (const file of files) {
    const text = await fs.readFile(file, "utf-8");
    if (showNumbers) {
        const lines = text.split("\n");
    lines.pop();

    let number = 1;
    for (const line of lines) {
        process.stdout.write(String(number).padStart(6) + "\t" + line + "\n");
        number = number + 1;
    }
    } else {
    process.stdout.write(text);
    }
}