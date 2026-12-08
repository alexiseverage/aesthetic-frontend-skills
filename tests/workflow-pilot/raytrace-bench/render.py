"""Render the original kiln bench as a binary PPM on standard output."""

import argparse
from math import floor, sin, sqrt
import sys


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, factor):
    return tuple(x * factor for x in a)


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def unit(a):
    return scale(a, 1 / sqrt(dot(a, a)))


def reflect(direction, normal):
    return subtract(direction, scale(normal, 2 * dot(direction, normal)))


EYE = (0, 2.38, -5.7)
FORWARD = unit(subtract((0, 0.83, 0), EYE))
UP = (0, FORWARD[2], -FORWARD[1])
RADIUS = 0.88
GLAZED = (-1.09, RADIUS, 0)
UNGLAZED = (1.09, RADIUS, 0)
LAMPS = {'overhead': (-1.9, 4.3, -3.4), 'grazing': (-3.2, 1.32, -2.75)}


def hit_sphere(origin, direction, center):
    offset = subtract(origin, center)
    along = dot(offset, direction)
    discriminant = along * along - dot(offset, offset) + RADIUS * RADIUS
    if discriminant < 0:
        return float('inf')
    distance = -along - sqrt(discriminant)
    return distance if distance > 0.001 else float('inf')


def hit_floor(origin, direction):
    return -origin[1] / direction[1] if direction[1] < -0.001 else float('inf')


def shadow(point, light):
    offset = subtract(light, point)
    distance = sqrt(dot(offset, offset))
    direction = scale(offset, 1 / distance)
    return any(hit_sphere(point, direction, center) < distance for center in (GLAZED, UNGLAZED))


def ground(point, lamp):
    light = unit(subtract(lamp, point))
    exposure = 0.24 + (0 if shadow(point, lamp) else 0.76 * light[1])
    tile = floor(point[0] / 0.67) + floor(point[2] / 0.67)
    color = (141, 137, 150) if tile % 2 else (83, 89, 111)
    return scale(color, exposure)


def surface(origin, direction, distance, center, lamp, glossy):
    point = add(origin, scale(direction, distance))
    normal = unit(subtract(point, center))
    light = unit(subtract(lamp, point))
    diffuse = max(0, dot(normal, light))
    view = scale(direction, -1)
    highlight = max(0, dot(normal, unit(add(light, view))))
    terracotta = (201, 99, 67)
    if not glossy:
        x, y, z = scale(point, 26)
        grain = 0.055 * sin(x + sin(y * 2.3) + z) + 0.035 * sin(y * 1.7 - z * 2)
        return add(scale(terracotta, 0.31 + 0.65 * diffuse + grain), scale((30, 26, 24), highlight ** 8))

    mirror = reflect(direction, normal)
    floor_distance = hit_floor(point, mirror)
    bounced = (78, 90, 125) if floor_distance == float('inf') else ground(add(point, scale(mirror, floor_distance)), lamp)
    if mirror[2] < -0.001:
        panel = add(point, scale(mirror, (lamp[2] - point[2]) / mirror[2]))
        if abs(panel[0] - lamp[0]) < 0.58 and abs(panel[1] - lamp[1]) < 0.38:
            return (252, 222, 182)
    return add(add(scale(terracotta, 0.19 + 0.52 * diffuse), scale(bounced, 0.56)), scale((96, 71, 45), highlight ** 90))


def pixel(direction, lamp):
    left = hit_sphere(EYE, direction, GLAZED)
    right = hit_sphere(EYE, direction, UNGLAZED)
    if left < right:
        return surface(EYE, direction, left, GLAZED, lamp, glossy=True)
    if right < float('inf'):
        return surface(EYE, direction, right, UNGLAZED, lamp, glossy=False)
    distance = hit_floor(EYE, direction)
    if distance < float('inf'):
        faded = min(0.85, max(0, (distance - 9) / 25))
        return add(scale(ground(add(EYE, scale(direction, distance)), lamp), 1 - faded), scale((42, 45, 63), faded))
    return (42, 45, 63)


def render(width, lamp):
    height = width * 4 // 9
    sys.stdout.buffer.write(f'P6\n{width} {height}\n255\n'.encode())
    for y in range(height):
        row = bytearray()
        lift = scale(UP, (height - 2 * y - 1) * 0.46 / width)
        for x in range(width):
            offset = ((2 * x + 1 - width) * 0.46 / width, 0, 0)
            direction = unit(add(add(FORWARD, lift), offset))
            row.extend(round(max(0, min(255, channel))) for channel in pixel(direction, lamp))
        sys.stdout.buffer.write(row)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lamp', choices=LAMPS)
    parser.add_argument('width', type=int, choices=(320, 720))
    args = parser.parse_args()
    render(args.width, LAMPS[args.lamp])
