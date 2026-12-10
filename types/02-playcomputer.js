import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
  const response = await fetch(url);
  if (!response.ok) {
    if (response.body.toLowerCase().includes("permission")) {
      console.error("You didn't have permission to get that URL");
    } else {
      console.error(`The request failed - body: ${response.body}`);
    }
    process.exit(1);
  }

  const contents = await response.json();

  console.log(contents);

  rl.close();
});

// TASK 2
// Read through this file and predict what it does.
// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.
// L10-11 - fetch error handling is not complete. Fetch should be in a `try/catch` blocks so that the possible network errors, DBS failures, CORS, etc. could be properly handled. 
// L10 - no url validation, so if parsing of the url didn't work, there a `TypeError` will be thrown.
// L12 - response.body is a ReadableStream (in the Fetch API), not a string. ReadableStream has no .toLowerCase() method, so this line will throw a `TypeError`. If we need to make it a string, we could use `.text()` method on response.
// L12 - response.body in the "permission" is not the best way to check if the permission is given. This is why a status code should be checked with 401 or 403 values which mean `Unauthorized`, or `Forbidden`, respectively.
// L12 and L15 - use of `response.body`  twice / streaming issue. Better approach would be by using a variable:
// `const bodyText = await response.text();`
// L20 - `response.json()` - can throw an error if the response body isn't a valid JSON format.
// L24 -  `rl.close();` -  is only called on successful code execution. In case of an error, `process.exit(1)` is called without closing of the rl, so some truncation can occurr of the stdout/stderr buffer.
// also, better process exit would be with `process.exitCode = 1;` and let node naturally conclude the execution with the appropriate error exit code.

