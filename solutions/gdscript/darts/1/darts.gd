func score(coord_x: float, coord_y: float) -> int:
    var distance = Vector2(coord_x,coord_y).length()
    if distance <= 1:
        return 10
    if distance <= 5:
        return 5
    if distance <= 10:
        return 1
    return 0
