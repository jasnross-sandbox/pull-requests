def run(items):
    """Return the names of items that need a look."""
    return [name for name, count in items if count < 5]
