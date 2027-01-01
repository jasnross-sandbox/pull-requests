def run(items):
    """Return the names of items with fewer than 5 units."""
    return [name for name, count in items if count < 5]
