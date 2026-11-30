def pluralize(n, word):
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def truncate(text, length):
    return text[:length] + "..." if len(text) > length else text


def slugify(text):
    return text.lower().strip().replace(" ", "-").replace("_", "-")
