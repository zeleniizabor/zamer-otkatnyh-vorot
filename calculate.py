def free_space(openings, counterweight, left, right):
    if len(openings) != 3 or min(openings) <= 0 or counterweight <= 0 or min(left, right) < 0:
        raise ValueError('Проверьте размеры')
    frame = min(openings) + counterweight
    return tuple(round(n, 3) for n in (frame, left - frame, right - frame))


if __name__ == '__main__':
    assert free_space([4, 4, 4], 2, 6.4, 4.8) == (6, 0.4, -1.2)
    assert free_space([4, 3.9, 4], 2, 6, 4.8) == (5.9, 0.1, -1.1)
    assert free_space([4, 4, 4], 2, 6, 6) == (6, 0, 0)
    print('Проверено 3 примера. Длины без монтажного запаса.')
