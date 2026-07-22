"""
Open Source Developer Toolkit
A collection of simple utilities for developers.
"""

import json
import hashlib


def pretty_json(data):
    """Format JSON data in a readable way."""
    return json.dumps(data, indent=2, ensure_ascii=False)


def sha256(text):
    """Create a SHA-256 hash from text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def word_count(text):
    """Count the number of words in a text."""
    return len(text.split())


if __name__ == "__main__":
    print("Open Source Developer Toolkit")
    print("-" * 30)

    example = {"project": "Developer Toolkit", "status": "active"}

    print("\nFormatted JSON:")
    print(pretty_json(example))

    print("\nSHA-256:")
    print(sha256("Hello Open Source"))

    print("\nWord count:")
    print(word_count("Hello from the Open Source Developer Toolkit!"))
