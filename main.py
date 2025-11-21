def is_bulky(width: float, height: float, length: float) -> bool:
    return (width * height * length >= 1000000) or (width >= 150 or height >= 150)


def is_heavy(mass: float) -> bool:
    return mass >= 20


def sort(width: float, height: float, length: float, mass: float) -> str:
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("All dimensions and mass must be positive numbers.")

    if not is_bulky(width, height, length) and not is_heavy(mass):
        return "STANDARD"

    if is_bulky(width, height, length) and is_heavy(mass):
        return "REJECTED"

    if is_bulky(width, height, length) or is_heavy(mass):
        return "SPECIAL"

    return "NOT_DEFINED"


if __name__ == "__main__":
    try:
        sort(-10.0, 10.0, 10.0, 10.0)
    except ValueError:
        pass
    try:
        assert sort(10.0, -10.0, 10.0, 10.0)
    except ValueError:
        pass
    try:
        assert sort(10.0, 10.0, -10.0, 10.0)
    except ValueError:
        pass
    try:
        assert sort(10.0, 10.0, 10.0, -10.0)
    except ValueError:
        pass
    assert sort(10.0, 10.0, 10.0, 10.0) == "STANDARD"
    assert sort(200.0, 10.0, 10.0, 10.0) == "SPECIAL"
    assert sort(10.0, 10.0, 10.0, 25.0) == "SPECIAL"
    assert sort(200.0, 100.0, 100.0, 25.0) == "REJECTED"
    assert sort(100.0, 100.0, 100.0, 100000.0) == "REJECTED"
    assert sort(100.0, 100.0, 1000000.0, 10.0) == "SPECIAL"

    print("All tests passed.")
