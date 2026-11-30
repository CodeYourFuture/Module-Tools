import { program } from "commander";

program.action(() => {
  console.log("hello world!");
});

program.parse();
