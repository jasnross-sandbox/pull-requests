def run(items):
    """Return the names of items with no units left."""
    return [name for name, count in items if count == 0]
