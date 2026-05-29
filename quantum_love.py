import turtle
import colorsys
import math 
import sys

print("Starting Quantum Love Visualization...")
print("=" * 50)
print("Quantum Love - Interactive Turtle Graphics")
print("=" * 50)
print("Window Size: 950x950 pixels")
print("Background Color: #040008 (Dark space)")
print("Animation Speed: 3 frames per tracer")
print("=" * 50)

screen=turtle.Screen()
screen.setup(width=950, height=950)
screen.bgcolor("#040008")
screen.title("Quantum Love")
turtle.tracer(3)
t=turtle.Turtle()
t.speed(0)
t.width(1)
t.hideturtle()
hud=turtle.Turtle()
hud.speed(0)
hud.hideturtle()
hud.penup()

is_paused=False
heart_beat_speed=3.0
num_rings=18
twist_factor=1.2
maifold_mode=0
palette_idx=0
camera_distance=420.0
master_time=0.0
rot_x=0.0
rot_y=0.0
rot_z=0.0

print("\nVisualization Parameters:")
print(f"  Heart Beat Speed: {heart_beat_speed}")
print(f"  Number of Rings: {num_rings}")
print(f"  Twist Factor: {twist_factor}")
print(f"  Camera Distance: {camera_distance}")
print(f"  Paused: {is_paused}")
print("\n" + "=" * 50)
print("Visualization ready! Close window to exit.")
print("=" * 50)

# Keep the window open
turtle.done()
