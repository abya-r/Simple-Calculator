from main import calculate

assert calculate("2+3*4") == 14
assert calculate("(2+3)*4") == 20
assert calculate("10-4-3") == 3
assert calculate("-5+2") == -3
print("All tests passed")
