import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
  // fetch can throw if I enter an invalid URL or the connection fails
  // The program needs a try/catch to handle that error
  const response = await fetch(url);

  if (!response.ok) {
    // response.body is a stream, so calling toLowerCase() on it throws a TypeError. I need to read it as text with await response.text() first
    if (response.body.toLowerCase().includes("permission")) {
      console.error("You didn't have permission to get that URL");
    } else {
      // To print the actual error message, I need to use the text returned by response.text() here too
      console.error(`The request failed - body: ${response.body}`);
    }
    process.exit(1);
  }

  // A successful response could contain HTML or plain text
  // If the body isn't valid JSON, response.json() throws an error
  const contents = await response.json();

  console.log(contents);

  rl.close();
});

// TASK 2
// Read through this file and predict what it does.
// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.

// I think the program asks me for a URL and fetches it
// If the request succeeds, it reads the response as JSON and prints it
// If the server returns an error, the program tries to check whether the error message mentions permission
