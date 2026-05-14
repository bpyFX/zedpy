"""
text_utils.py — Simple text utility functions.

This module demonstrates how to write reusable helper functions in Python.
Each function includes a docstring, type hints, and inline comments explaining
the logic so you can learn from the implementation.

Usage:
    from lib import text_utils

    text_utils.slugify("Hello World!")   # "hello-world"
    text_utils.word_count("one two three")  # 3
    text_utils.title_case("hello world")    # "Hello World"
"""


def slugify(text: str, separator: str = "-") -> str:
    """Convert a string into a URL-safe slug.

    A slug is a human-readable identifier often used in URLs. This function
    lowercases the text, replaces spaces with the separator, and strips out
    any characters that aren't alphanumeric or the separator.

    Args:
        text: The input string to convert.
        separator: The character to use between words. Defaults to "-".

    Returns:
        A cleaned, lowercase slug string.

    Example:
        >>> slugify("Hello World!")
        'hello-world'
        >>> slugify("Python 3.11 Is Great", "_")
        'python_3_11_is_great'
    """
    # Step 1: Lowercase everything
    slug = text.lower()

    # Step 2: Replace spaces with the separator
    slug = slug.replace(" ", separator)

    # Step 3: Remove any character that isn't alphanumeric or the separator
    # This keeps the slug clean and URL-safe
    cleaned = []
    for char in slug:
        if char.isalnum() or char == separator:
            cleaned.append(char)
    slug = "".join(cleaned)

    # Step 4: Collapse multiple separators into one and strip edges
    while separator + separator in slug:
        slug = slug.replace(separator + separator, separator)
    slug = slug.strip(separator)

    return slug


def word_count(text: str) -> int:
    """Count the number of words in a string.

    Words are defined as sequences of non-whitespace characters. This is the
    same behavior as Python's built-in str.split() when called with no arguments.

    Args:
        text: The input string to count words in.

    Returns:
        The number of words found.

    Example:
        >>> word_count("one two three")
        3
        >>> word_count("  hello   world  ")
        2
    """
    # str.split() with no arguments splits on any whitespace and ignores
    # leading/trailing whitespace and consecutive spaces
    words = text.split()
    return len(words)


def title_case(text: str) -> str:
    """Convert a string to proper title case.

    Title case means the first letter of each word is uppercase and the rest
    are lowercase. This is useful for formatting names, headings, or any text
    that needs consistent capitalization.

    Args:
        text: The input string to convert.

    Returns:
        The title-cased string.

    Example:
        >>> title_case("hello world")
        'Hello World'
        >>> title_case("PYTHON is GREAT")
        'Python Is Great'
    """
    # str.title() handles most cases, but it has a quirk with apostrophes:
    # "they're" becomes "They'Re". For simple use cases this is fine.
    return text.title()
