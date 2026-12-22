"""Search for matching lines in one or more files."""

def grep(pattern, flags, files):
    """Return the lines that match the search pattern."""

    show_line_number = "-n" in flags
    show_only_files = "-l" in flags
    ignore_case = "-i" in flags
    invert_match = "-v" in flags
    match_entire_line = "-x" in flags

    results = []

    for file in files:
        with open(file, "r", encoding="utf-8") as current_file:
            lines = current_file.readlines()

        file_has_match = False

        for line_number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            if ignore_case:
                search_text = text.lower()
                search_pattern = pattern.lower()
            else:
                search_text = text
                search_pattern = pattern

            if match_entire_line:
                matches = search_text == search_pattern
            else:
                matches = search_pattern in search_text

            if invert_match:
                matches = not matches

            if matches:
                file_has_match = True

                if show_only_files:
                    continue

                result = ""

                if len(files) > 1:
                    result += file + ":"

                if show_line_number:
                    result += str(line_number) + ":"

                result += text
                results.append(result)

        if show_only_files and file_has_match:
            results.append(file)

    return "".join(result + "\n" for result in results)
