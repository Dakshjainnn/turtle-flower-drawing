import turtle
import math

# --- Reusable Drawing Functions ---

def draw_petal(t, radius, color):
    """Draws a single, filled petal."""
    t.color(color)
    t.begin_fill()
    t.circle(radius, 60)
    t.left(120)
    t.circle(radius, 60)
    t.end_fill()

def draw_stem(t, stem_length, stem_width):
    """Draws a green stem with two leaves."""
    t.penup()
    t.goto(0, 0)
    t.setheading(-90)
    t.pendown()
    
    # Stem properties
    t.color("#228B22") # Forest Green
    t.width(stem_width)
    t.forward(stem_length)
    
    # Draw first leaf
    leaf_pos_1 = -stem_length * 0.4
    t.penup()
    t.goto(0, leaf_pos_1)
    t.setheading(140)
    t.pendown()
    draw_petal(t, stem_length / 4, "#6B8E23") # Olive Drab

    # Draw second leaf
    leaf_pos_2 = -stem_length * 0.65
    t.penup()
    t.goto(0, leaf_pos_2)
    t.setheading(-60)
    t.pendown()
    draw_petal(t, stem_length / 4, "#6B8E23") # Olive Drab

def draw_flower_head(t):
    """Draws a beautiful, multi-layered sunflower head."""
    # --- Layer 1: Back Petals (Darker) ---
    t.setheading(0)
    for _ in range(18):
        draw_petal(t, 80, "#FF8C00") # DarkOrange
        t.left(20)
        
    # --- Layer 2: Front Petals (Brighter & Varied) ---
    petal_colors = ["#FFD700", "#FFC300", "#FFA500"] # Gold, Goldenrod, Orange
    t.setheading(10) # Offset the front petals slightly
    for i in range(18):
        # Cycle through the list of colors
        color = petal_colors[i % len(petal_colors)]
        draw_petal(t, 100, color)
        t.left(20)
        
    # --- Center of the Flower (Spiral Seed Pattern) ---
    t.penup()
    t.goto(0,0)
    t.dot(10, "#5C4033") # Center dot, Saddle Brown
    
    # Draw a spiral of dots for the seeds
    angle = 0
    for i in range(200):
        # Use a golden angle for a natural-looking spiral (phyllotaxis)
        angle = i * 137.5 
        radius = 2 * math.sqrt(i)
        
        # Convert polar coordinates (radius, angle) to cartesian (x, y)
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        
        t.goto(x, y)
        t.dot(4, "#5C4033") # Saddle Brown

# --- Main Program ---
if __name__ == "__main__":
    # Setup the screen
    screen = turtle.Screen()
    screen.bgcolor("#87CEEB") # Sky Blue background
    screen.title("Beautiful Sunflower")

    # Setup the turtle
    flower_turtle = turtle.Turtle()
    flower_turtle.speed(0) # Fastest drawing speed
    flower_turtle.hideturtle()

    # --- Draw the flower in order ---
    
    # 1. Draw the stem and leaves
    draw_stem(flower_turtle, 250, 8)
    
    # 2. Return to the origin to draw the flower head
    flower_turtle.penup()
    flower_turtle.goto(0, 0)
    
    # 3. Draw the beautiful multi-layered flower head
    draw_flower_head(flower_turtle)

    # Keep the window open until clicked
    screen.exitonclick()