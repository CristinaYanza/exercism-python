import re


class StackUnderflowError(Exception):
    """Raised when there are not enough values in the stack."""


def evaluate(input_data):
    stack = []
    definitions = {}

    def execute(words):
        index = 0

        while index < len(words):
            word = words[index].lower()

            # Definir una nueva palabra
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

                    if item in definitions:
                        definition.extend(definitions[item])
                    else:
                        definition.append(item)

                    index += 1

                if index >= len(words):
                    raise ValueError("illegal operation")

                definitions[name] = definition

            # Números enteros, positivos o negativos
            elif re.fullmatch(r"-?[0-9]+", word):
                stack.append(int(word))

            # Palabras definidas por el usuario
            elif word in definitions:
                execute(definitions[word])

            # Operaciones aritméticas
            elif word in ("+", "-", "*", "/"):
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                second = stack.pop()
                first = stack.pop()

                if word == "+":
                    stack.append(first + second)

                elif word == "-":
                    stack.append(first - second)

                elif word == "*":
                    stack.append(first * second)

                else:
                    if second == 0:
                        raise ZeroDivisionError("divide by zero")

                    result = abs(first) // abs(second)

                    if (first < 0) != (second < 0):
                        result = -result

                    stack.append(result)

            # DUP
            elif word == "dup":
                if len(stack) < 1:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                stack.append(stack[-1])

            # DROP
            elif word == "drop":
                if len(stack) < 1:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                stack.pop()

            # SWAP
            elif word == "swap":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                stack[-1], stack[-2] = stack[-2], stack[-1]

            # OVER
            elif word == "over":
                if len(stack) < 2:
                    raise StackUnderflowError(
                        "Insufficient number of items in stack"
                    )

                stack.append(stack[-2])

            else:
                raise ValueError("undefined operation")

            index += 1

    for line in input_data:
        execute(line.split())

    return stack
