const fs = require("fs");
const path = require("path");
const vm = require("vm");

function loadParseArgs() {
  const source = fs.readFileSync(path.join(__dirname, "..", "cat.js"), "utf8");
  const context = {
    module: { exports: {} },
    exports: {},
    require,
    process: { argv: ["node", "cat.js"] },
    console: { log: jest.fn(), error: jest.fn() },
  };

  vm.runInNewContext(`${source}\nmodule.exports = { parseArgs };`, context, {
    filename: "cat.js",
  });

  return (argv) => context.module.exports.parseArgs(argv);
}

describe("parseArgs", () => {
  const parseArgs = loadParseArgs();

  test("defaults to no flags and parses a file path", () => {
    expect(parseArgs(["node", "cat.js", "sample-files/1.txt"])).toEqual({
      number: false,
      numberNonblank: false,
      filePaths: ["sample-files/1.txt"],
    });
  });

  test("recognizes -n", () => {
    expect(parseArgs(["node", "cat.js", "-n", "sample-files/1.txt"])).toEqual({
      number: true,
      numberNonblank: false,
      filePaths: ["sample-files/1.txt"],
    });
  });

  test("recognizes --number", () => {
    expect(
      parseArgs(["node", "cat.js", "--number", "sample-files/1.txt"]),
    ).toEqual({
      number: true,
      numberNonblank: false,
      filePaths: ["sample-files/1.txt"],
    });
  });

  test("recognizes -b", () => {
    expect(parseArgs(["node", "cat.js", "-b", "sample-files/3.txt"])).toEqual({
      number: false,
      numberNonblank: true,
      filePaths: ["sample-files/3.txt"],
    });
  });

  test("recognizes --number-nonblank", () => {
    expect(
      parseArgs(["node", "cat.js", "--number-nonblank", "sample-files/3.txt"]),
    ).toEqual({
      number: false,
      numberNonblank: true,
      filePaths: ["sample-files/3.txt"],
    });
  });

  test("number-nonblank overrides number", () => {
    expect(
      parseArgs(["node", "cat.js", "-n", "-b", "sample-files/3.txt"]),
    ).toEqual({
      number: false,
      numberNonblank: true,
      filePaths: ["sample-files/3.txt"],
    });
  });

  test("number-nonblank overrides number regardless of order", () => {
    expect(
      parseArgs(["node", "cat.js", "-b", "-n", "sample-files/3.txt"]),
    ).toEqual({
      number: false,
      numberNonblank: true,
      filePaths: ["sample-files/3.txt"],
    });
  });

  test("uses the last non-option argument as the file path", () => {
    expect(
      parseArgs(["node", "cat.js", "sample-files/1.txt", "sample-files/2.txt"]),
    ).toEqual({
      number: false,
      numberNonblank: false,
      filePaths: ["sample-files/1.txt", "sample-files/2.txt"],
    });
  });

  test("returns a null file path when no arguments are provided", () => {
    expect(parseArgs(["node", "cat.js"])).toEqual({
      number: false,
      numberNonblank: false,
      filePaths: [],
    });
  });
});
