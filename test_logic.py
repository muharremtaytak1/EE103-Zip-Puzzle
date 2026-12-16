from game_logic import is_adjacent, can_move, is_solved


# -----------------------------------
# TEST is_adjacent
# -----------------------------------

assert is_adjacent((0, 0), (0, 1)) == True

assert is_adjacent((0, 0), (1, 0)) == True

assert is_adjacent((0, 0), (1, 1)) == False


# -----------------------------------
# TEST LEVEL
# -----------------------------------

level = {
    "size": 2,
    "start": (0, 0),
    "end": (1, 0),
    "numbers": {
        (0, 0): 1,
        (1, 0): 2
    }
}


# -----------------------------------
# TEST can_move
# -----------------------------------

assert can_move([], (0, 0), level) == True

assert can_move([(0, 0)], (0, 1), level) == True

assert can_move([(0, 0)], (1, 1), level) == False


# -----------------------------------
# TEST is_solved
# -----------------------------------

correct_path = [
    (0, 0),
    (0, 1),
    (1, 1),
    (1, 0)
]

incomplete_path = [
    (0, 0),
    (0, 1)
]

wrong_path = [
    (0, 0),
    (1, 0),
    (1, 1),
    (0, 1)
]

assert is_solved(correct_path, level) == True

assert is_solved(incomplete_path, level) == False

assert is_solved(wrong_path, level) == False


print("All 9 tests passed!")