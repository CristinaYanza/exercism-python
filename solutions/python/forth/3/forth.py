"""Evaluator for a simple subset of the Forth programming language."""

import re


class StackUnderflowError(Exception):
    """Raised when there are not enough values in the stack."""


def evaluate(input_data):
    """Evaluate Forth instructions and return the final stack."""
    stack = []
    definitions = {}

    def require_stack(size):
        """Check whether the stack contains enough values."""
        if len(stack) < size:
            raise StackUnderflowError(
                "Insufficient number of items in stack"
            )

    def divide(first, second):
        """Divide integers, rounding the result toward zero."""
        if second == 0:
            raise ZeroDivisionError("divide by zero")

        result = abs(first) // abs(second)

        if (first < 0) != (second < 0):
            result = -result

        return result

    def add():
        """Add the two top values."""
        require_stack(2)
        second = stack.pop()
        first = stack.pop()
        stack.append(first + second)

    def subtract():
        """Subtract the top value from the second value."""
        require_stack(2)
        second = stack.pop()
        first = stack.pop()
        stack.append(first - second)

    def multiply():
        """Multiply the two top values."""
        require_stack(2)
        second = stack.pop()
        first = stack.pop()
        stack.append(first * second)

    def divide_values():
        """Divide the second value by the top value."""
        require_stack(2)
        second = stack.pop()
        first = stack.pop()
        stack.append(divide(first, second))

    def duplicate():
        """Duplicate the top value."""
        require_stack(1)
        stack.append(stack[-1])

    def drop():
        """Remove the top value."""
        require_stack(1)
        stack.pop()

    def swap():
        """Exchange the two top values."""
        require_stack(2)
        stack[-1], stack[-2] = stack[-2], stack[-1]

    def over():
        """Copy the second value to the top."""
        require_stack(2)
        stack.append(stack[-2])

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide_values,
        "dup": duplicate,
        "drop": drop,
        "swap": swap,
        "over": over,
    }

    def execute(words):
        """Execute a sequence of Forth words."""
        index = 0

        while index < len(words):
            word = words[index].lower()

            if word == ":":
                if index + 1 >= len(words):
                    raise ValueError("illegal operation")

                name = words[index + 1].lower()

                if re.fullmatch(r"-?[0-9]+", name):
                    raise ValueError("illegal operation")

                definition = []
                index += 2

                while index < len(words) and words[index] != ";":
                    item = words[index].lower()
                    definition.extend(definitions.get(item, [item]))
                    index += 1

                if index >= len(words):
                    raise ValueError("illegal operation")

                definitions[name] = definition

            elif re.fullmatch(r"-?[0-9]+", word):
                stack.append(int(word))

            elif word in definitions:
                execute(definitions[word])

            elif word in operations:
                operations[word]()

            else:
                raise ValueError("undefined operation")

            index += 1

    for line in input_data:
        execute(line.split())

    return stack
