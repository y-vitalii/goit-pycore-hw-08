def input_error(func):
    """Decorator to handle common user input errors."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone number 10 digits long, please."
        except KeyError:
            return "Contact not found"
        except IndexError:
            return "Give me name and phone please"

    return inner