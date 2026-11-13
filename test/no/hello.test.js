"use strict";

const assert = require("node:assert/strict");
const test = require("node:test");

const { helloWorld } = require("../../hello");

test("helloWorld returns Hello, World!", () => {
  assert.equal(helloWorld(), "Hello, World!");
});
