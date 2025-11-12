import turtle
import json

def draw_from_json(json_file):
    # Configurar turtle
    screen = turtle.Screen()
    screen.bgcolor("black")
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    turtle.tracer(0, 0)

    # Cargar regiones
    with open(json_file, 'r', encoding='utf-8') as f:
        regions = json.load(f)

    # calcular limites para centrar el dibujo
    all_points = [(pt[0], pt[1]) for region in regions for pt in region.get('points', [])]
    if not all_points:
        return

    min_x = min(point[0] for point in all_points)
    max_x = max(point[0] for point in all_points)
    min_y = min(point[1] for point in all_points)
    max_y = max(point[1] for point in all_points)

    center_x = (min_x + max_x) / 2
    center_y = (min_y + max_y) / 2

    # Dibujar regiones
    for region in regions:
        color = region.get('color', '#FFFFFF')
        points = region.get('points', [])
        if len(points) < 2:
            continue

        t.penup()
        t.goto(points[0][0] - center_x, points[0][1] - center_y)
        t.pendown()
        t.fillcolor(color)
        t.begin_fill()
        for point in points[1:]:
            t.goto(point[0] - center_x, point[1] - center_y)
        t.goto(points[0][0] - center_x, points[0][1] - center_y)  # Cerrar el polígono
        t.end_fill()

    turtle.update()
    turtle.done()

if __name__ == "__main__":
    # Reemplaza 'regions.json' por la ruta a tu archivo JSON
    draw_from_json("regions.json")
```# filepath: c:\Users\galin\OneDrive\Documentos\GitHub\sandreke_girasoles.py
import turtle
import json

def draw_from_json(json_file):
    # Configurar turtle
    screen = turtle.Screen()
    screen.bgcolor("black")
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    turtle.tracer(0, 0)

    # Cargar regiones
    with open(json_file, 'r', encoding='utf-8') as f:
        regions = json.load(f)

    # calcular limites para centrar el dibujo
    all_points = [(pt[0], pt[1]) for region in regions for pt in region.get('points', [])]
    if not all_points:
        return

    min_x = min(point[0] for point in all_points)
    max_x = max(point[0] for point in all_points)
    min_y = min(point[1] for point in all_points)
    max_y = max(point[1] for point in all_points)

    center_x = (min_x + max_x) / 2
    center_y = (min_y + max_y) / 2

    # Dibujar regiones
    for region in regions:
        color = region.get('color', '#FFFFFF')
        points = region.get('points', [])
        if len(points) < 2:
            continue

        t.penup()
        t.goto(points[0][0] - center_x, points[0][1] - center_y)
        t.pendown()
        t.fillcolor(color)
        t.begin_fill()
        for point in points[1:]:
            t.goto(point[0] - center_x, point[1] - center_y)
        t.goto(points[0][0] - center_x, points[0][1] - center_y)  # Cerrar el polígono
        t.end_fill()

    turtle.update()
    turtle.done()

if __name__ == "__main__":
    # Reemplaza 'regions.json' por la ruta a tu archivo JSON
    draw_from_json("regions.json")