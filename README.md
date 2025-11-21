### 1. Helper Functions

Two functions determine the characteristics of a package:

#### is_bulky() -> Responsible for checking whether a package is bulky based on:

Volume ≥ 1,000,000 and Any dimension ≥ 150

#### is_heavy() -> Checks if the package mass is at least 20.

### 2. Package Classification Function

The core logic lives in the sort() function.
It follows these steps:

Validate input: all values must be positive.

Determine characteristics using the helper functions.

### 3. Built-In Tests

At the bottom of the file, several test cases confirm that the implementation works as expected.
They include Validating error raising for negative inputs, testing each classification type and, printing All tests passed at the end.

This acts as a lightweight manual test suite without requiring external tools.

### 4. Running Appplication

To run the application, simpy run python file, and the tests are going to be executed to show that the code is correct implemented.
