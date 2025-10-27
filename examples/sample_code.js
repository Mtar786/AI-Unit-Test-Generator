/*
  A simple module for demonstration purposes.

  This file contains two basic mathematical functions written in
  JavaScript. It is provided as an example input for the AI Unit Test
  Generator. You can run the generator against this file to see how
  the tool produces Jest test cases and reasoning.
*/

function add(a, b) {
  return a + b;
}

function multiply(a, b) {
  return a * b;
}

module.exports = {
  add,
  multiply,
};