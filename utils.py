def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate average of an empty or null list")
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    name = user.get("name") if user else None
    if name is None:
        raise ValueError("User has no 'name' field")
    return name.upper()