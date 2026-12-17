import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
  // Didn't use try/catch to handle uncaught errors
  const response = await fetch(url);
  if (!response.ok) {
    // Response isn't a string so .toLowerCase() will give an error
    if (response.body.toLowerCase().includes("permission")) {
      console.error("You didn't have permission to get that URL");
    } else {
      console.error(`The request failed - body: ${response.body}`);
    }
    process.exit(1);
  }

  // Will give error if response isn't valid json
  const contents = await response.json();

  console.log(contents);

  rl.close();
});

// TASK 2
// Read through this file and predict what it does.
// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.

// Prediction:
// Asks user for url input
// Fetches from the url
// Checks response code
// If everything went well it'll print response to console
