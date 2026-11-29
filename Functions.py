import turtle
screen=turtle.Screen()
screen.bgcolor("light blue")
pen=turtle.Turtle()
pen.color("purple")
def square(colour,size):
   pen.color(colour)
   pen.fillcolor(colour)
   pen.begin_fill()
   for i in range(4):
      pen.forward(size)
      pen.right(90)
   pen.end_fill()  

      


def triangle (colour,size):
   pen.color(colour)
   pen.fillcolor(colour)
   pen.begin_fill()
   for i in range(3):
      pen.forward(size)
      pen.left(120)
   pen.end_fill()   



square("blue",200)
triangle("green",200)
pen.up()  
pen.goto(20,-20)  
pen.down()  
square("red",60)
pen.forward(100)
square("yellow",60)





screen.mainloop()



