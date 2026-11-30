"""Module to evaluate simple word-based math questions."""

def answer(question):
    """Evaluate a mathematical question written in words."""

    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    expression = question[8:-1]
    tokens = expression.split()

    if not tokens:
        raise ValueError("syntax error")

    try:
        result = int(tokens[0])
    except ValueError:
        raise ValueError("syntax error") from None

    operations = {
        "plus": "+",
        "minus": "-",
        "multiplied by": "*",
        "divided by": "/",
    }

    index = 1

    while index < len(tokens):
        if index >= len(tokens):
            raise ValueError("syntax error")

        operation = tokens[index]

        if operation in ("multiplied", "divided"):
            if index + 1 >= len(tokens) or tokens[index + 1] != "by":
                raise ValueError("syntax error")

            operation = operation + " by"
            index += 1

        if operation not in operations:
            if operation.isalpha():
                raise ValueError("unknown operation")
            raise ValueError("syntax error")

        index += 1

        if index >= len(tokens):
            raise ValueError("syntax error")

        try:
            number = int(tokens[index])
        except ValueError:
            raise ValueError("syntax error") from None

        if operations[operation] == "+":
            result += number
        elif operations[operation] == "-":
            result -= number
        elif operations[operation] == "*":
            result *= number
        elif operations[operation] == "/":
            if number == 0:
                raise ValueError("syntax error")
            result = int(result / number)

        index += 1

    return result