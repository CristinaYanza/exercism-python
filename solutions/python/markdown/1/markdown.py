""" Markdown parser refactored for readability and maintainability. """

import re


def convert_inline_formatting(text):
    """Convert bold and italic Markdown syntax into HTML."""
    text = re.sub(r'__(.*?)__', r'<strong>\1</strong>', text)
    text = re.sub(r'_(.*?)_', r'<em>\1</em>', text)
    return text


def convert_heading(line):
    """Convert a Markdown heading into its corresponding HTML tag."""
    match = re.match(r'^(#{1,6}) (.*)$', line)

    if match:
        level = len(match.group(1))
        content = match.group(2)
        return f'<h{level}>{content}</h{level}>'

    return None


def convert_line(line):
    """Convert a regular Markdown line into an HTML paragraph."""
    return f'<p>{convert_inline_formatting(line)}</p>'


def parse(markdown):
    """Parse Markdown text and return the corresponding HTML."""
    lines = markdown.split('\n')
    result = []
    inside_list = False

    for line in lines:
        heading = convert_heading(line)

        if heading is not None:
            if inside_list:
                result.append('</ul>')
                inside_list = False

            result.append(heading)
            continue

        list_match = re.match(r'^\* (.*)$', line)

        if list_match:
            if not inside_list:
                result.append('<ul>')
                inside_list = True

            item = convert_inline_formatting(list_match.group(1))
            result.append(f'<li>{item}</li>')
            continue

        if inside_list:
            result.append('</ul>')
            inside_list = False

        if line.startswith(('<h', '<ul', '<p', '<li')):
            result.append(line)
        else:
            result.append(convert_line(line))

    if inside_list:
        result.append('</ul>')

    return ''.join(result)