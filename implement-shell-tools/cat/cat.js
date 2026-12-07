import process from "node:process";
import { promises as fs } from "node:fs";

const args = process.argv.slice(2);
const showNumbers = args.includes("-n");
const numberNonBlank = args.includes("-b");
const files = args.filter((arg) => arg !== "-n" && arg !== "-b");

for (const file of files) {
    const text = await fs.readFile(file, "utf-8");
    if (showNumbers || numberNonBlank) {
        const lines = text.split("\n");
    if (lines[lines.length -1] === ""){
        lines.pop();
    }
    
    

    let number = 1;
    for (const line of lines) {
        if (numberNonBlank && line === "") {
        process.stdout.write("\n");
        } else {
        process.stdout.write(String(number).padStart(6) + "\t" + line + "\n");
        number = number + 1;
        }
    }
    } else {
    process.stdout.write(text);
    }
}