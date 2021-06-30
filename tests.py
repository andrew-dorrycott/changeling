from algorithm import calculate_change

# Exactly 1 of everything
expected = {1.0: 1, 0.5: 1, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}
result = calculate_change(1.91)
assert expected == result


# Nothing given
expected = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 0, 0.01: 0}
result = calculate_change(0.00)
assert expected == result


# All but N & up
expected = {1.0: 0, 0.5: 1, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}
result = calculate_change(0.91)
assert expected == result

expected = {1.0: 0, 0.5: 0, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}
result = calculate_change(0.41)
assert expected == result

expected = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 1, 0.05: 1, 0.01: 1}
result = calculate_change(0.16)
assert expected == result

expected = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 1, 0.01: 1}
result = calculate_change(0.06)
assert expected == result

expected = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 0, 0.01: 1}
result = calculate_change(0.01)
assert expected == result


# Two of everything but in least amount of coin
expected = {1.0: 3, 0.5: 1, 0.25: 1, 0.1: 0, 0.05: 1, 0.01: 2}
result = calculate_change(3.82)
assert expected == result


# Nine of everything but in least amount of coin
expected = {1.0: 17, 0.5: 0, 0.25: 0, 0.1: 1, 0.05: 1, 0.01: 4}
result = calculate_change(17.19)
assert expected == result
