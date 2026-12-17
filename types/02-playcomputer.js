// Syntax error created by the import statements, as they can only be used inside modules.
import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
	input: process.stdin,
	output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
	// If the user enters an invalid URL, for example one without https:, fetch() throws an error that is not handled.
	const response = await fetch(url);
	if (!response.ok) {
		// response is not a string, so the method .toLowerCase() cannot be used.
		if (response.body.toLowerCase().includes("permission")) {
			console.error("You didn't have permission to get that URL");
		} else {
			console.error(`The request failed - body: ${response.body}`);
		}
		process.exit(1);
	}

	// The response does not contain JSON, so the program throws a SyntaxError.
	const contents = await response.json();

	console.log(contents);

	rl.close();
});

// TASK 2
// Read through this file and predict what it does.

// on running the program, a terminal prompt will appear, asking to input a url.

// after the url is inputted, the program will fetch a response from it.

// if there response was not ok, there are two possible outcomes. both print an error message in the console, but which message depends on if the response body includes the word "permission".

// if the response is ok, the program extracts the response content and logs it in the console.

// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.
