import graphics
from graphics import circle ,rectangle
from graphics.tdgraphics import cuboid, sphere
from graphics.circle import*5
r=float(input("Enter the radius of the circle:"))
print("Area of circle is:",circle.area_circle(r))
print("Perimeter of a circle is:",circle.perimeter_circle(r))
l1=float(input("Enter the length of the rectangle:"))
b1=float(input("Enter the breadth of the rectangle:"))
print("Area of a rectangle is:",rectangle.area_rec(l1,b1))
print("Perimeter of a rectangle is:",rectangle.perimeter_rec(l1,b1))
l2=float(input("Enter the length of the cuboid:"))
b2=float(input("Enter the breadth of the cuboid:"))
h=float(input("Enter the height of the cuboid:"))
print("Area of a cuboid is" , cuboid.area_cuboid (l2, b2, h))
print("Area of a cuboid is" , cuboid.perimeter_cuboid (l2, b2, h))
r1=float(input("Enter the radius of the sphere:"))
print("Area of a sphere is:",sphere.area_sphere(r1))
print("Perimeter of a sphere is:",sphere.perimeter_sphere(r1))