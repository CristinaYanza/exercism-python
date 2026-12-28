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

    arithmetic = {
        "+": lambda first, second: first + second,
        "-": lambda first, second: first - second,
        "*": lambda first, second: first * second,
        "/": divide,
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
                    definition.extend(
                        definitions.get(item, [item])
                    )
                    index += 1

                if index >= len(words):
                    raise ValueError("illegal operation")

                definitions[name] = definition

            elif re.fullmatch(r"-?[0-9]+", word):
                stack.append(int(word))

            elif word in definitions:
                execute(definitions[word])

            elif word in arithmetic:
                require_stack(2)
                second = stack.pop()
                first = stack.pop()
                stack.append(arithmetic[word](first, second))

            elif word == "dup":
                require_stack(1)
                stack.append(stack[-1])

            elif word == "drop":
                require_stack(1)
                stack.pop()

            elif word == "swap":
                require_stack(2)
                stack[-1], stack[-2] = stack[-2], stack[-1]

            elif word == "over":
                require_stack(2)
                stack.append(stack[-2])

            else:
                raise ValueError("undefined operation")

            index += 1

    for line in input_data:
        execute(line.split())

    return stack
