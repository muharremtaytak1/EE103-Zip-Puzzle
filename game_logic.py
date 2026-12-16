def is_adjacent(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def can_move(path, cell, level):
    size = level["size"]
    numbers = level["numbers"]

    row, col = cell

    if not (0 <= row < size and 0 <= col < size):
        return False

    if not path:
        return cell == level["start"]

    if not is_adjacent(path[-1], cell):
        return False

    if cell in path:
        return False

    if cell in numbers:
        visited_numbers = [
            numbers[p] for p in path if p in numbers
        ]

        next_number = len(visited_numbers) + 1

        if numbers[cell] != next_number:
            return False

    return True


def is_solved(path, level):
    size = level["size"]
    numbers = level["numbers"]

    if len(path) != size * size:
        return False

    if not path or path[0] != level["start"]:
        return False

    if path[-1] != level["end"]:
        return False

    if len(set(path)) != len(path):
        return False

    if any(
        not (0 <= r < size and 0 <= c < size)
        for r, c in path
    ):
        return False

    for i in range(len(path) - 1):
        if not is_adjacent(path[i], path[i + 1]):
            return False

    visited_numbers = [
        numbers[p] for p in path if p in numbers
    ]

    return visited_numbers == list(
        range(1, len(numbers) + 1)
    )