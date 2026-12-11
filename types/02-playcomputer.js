import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
  // fetch error handling is not complete. Fetch should be in a `try/catch` blocks so that the possible network errors, DBS failures, CORS, etc. could be properly handled.
  const response = await fetch(url); //  no url validation, so if parsing of the url didn't work, there a `TypeError` will be thrown.

  if (!response.ok) {
    // response.body is a ReadableStream (or null), not a string. ReadableStream has no .toLowerCase() method, so this line immediately throws a `TypeError` (causing an unhandled promise rejection inside this async callback before `else` or `process.exit(1)` is ever reached).
    // Checking the response body for "permission" is also not the best way to detect authorization errors — checking `response.status === 401 || response.status === 403` (`Unauthorized` / `Forbidden`) is more reliable.
    // To read the body as text, we must consume the stream once into a string first:
    // `const bodyText = await response.text();`
    if (response.body.toLowerCase().includes("permission")) {
      console.error("You didn't have permission to get that URL");
    } else {
      console.error(`The request failed - body: ${response.body}`); // even if reached, interpolating a ReadableStream prints `[object ReadableStream]` instead of the text; use `bodyText` from `await response.text()` instead.
    }
    process.exit(1); // better process exit would be with `process.exitCode = 1;` and let node naturally conclude the execution with the appropriate error exit code.
  }

  const contents = await response.json(); // `response.json()` - can throw an error if the response body isn't a valid JSON format.

  console.log(contents);

  rl.close(); // is only called on successful code execution. In case of an error, `process.exit(1)` is called without closing of the rl, so some truncation can occurr of the stdout/stderr buffer.
});

// TASK 2
// Read through this file and predict what it does.
// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.
