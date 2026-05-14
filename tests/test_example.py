"""
test_example.py — Example test for the ZedPy learning environment.

This test demonstrates how to write unit tests using pytest.
It imports from the lib/ package and verifies that the text_utils
utility functions work as expected.

Run tests from the project root:
    pytest
"""

from lib.text_utils import slugify, title_case, word_count


class TestSlugify:
    """Tests for the slugify function."""

    def test_basic_slugify(self):
        """Test that basic text is converted to a slug."""
        result = slugify("Hello World!")
        assert result == "hello-world"

    def test_slugify_with_custom_separator(self):
        """Test that custom separator is respected."""
        result = slugify("Python Is Great", separator="_")
        assert result == "python_is_great"

    def test_slugify_removes_special_characters(self):
        """Test that special characters are stripped."""
        result = slugify("Hello, World! How are you?")
        assert result == "hello-world-how-are-you"

    def test_slugify_handles_empty_string(self):
        """Test that empty string returns empty string."""
        result = slugify("")
        assert result == ""


class TestWordCount:
    """Tests for the word_count function."""

    def test_basic_word_count(self):
        """Test counting words in a simple string."""
        result = word_count("one two three")
        assert result == 3

    def test_word_count_ignores_extra_spaces(self):
        """Test that extra whitespace is handled correctly."""
        result = word_count("  hello   world  ")
        assert result == 2

    def test_word_count_empty_string(self):
        """Test that empty string returns 0."""
        result = word_count("")
        assert result == 0


class TestTitleCase:
    """Tests for the title_case function."""

    def test_basic_title_case(self):
        """Test that lowercase text is converted to title case."""
        result = title_case("hello world")
        assert result == "Hello World"

    def test_title_case_normalizes_uppercase(self):
        """Test that uppercase text is normalized."""
        result = title_case("PYTHON IS GREAT")
        assert result == "Python Is Great"
