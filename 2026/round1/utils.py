def to_grid(input: str) -> list[list[str]]:
    output: list[list[str]] = []

    for item in input.split():
        output.append(list(item))

    return output
