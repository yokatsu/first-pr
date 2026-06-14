def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"


def farewell(name):
    """Return a farewell message."""
    return f"Goodbye, {name}!"


def main():
    message = greet("World")
    print(message)

    bye = farewell("World")
    print(bye)


if __name__ == "__main__":
    main()
