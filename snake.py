from turtle import Turtle
STARTING_POS = [(0,0), (-20,0), (-40,0)]
MOVE_DIST = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
class Snake:
    def __init__(self):
        self.segments = []
        self.reset()
        
    def create_snake(self):
        for pos in STARTING_POS:
            self.add_segment(pos)
 
    
    def move(self):
        for seg_num in range(len(self.segments) -1 ,0,-1):
            new_pos = (self.segments[seg_num - 1].xcor(), self.segments[seg_num-1].ycor())
            self.segments[seg_num].goto(new_pos)
        self.head.forward(MOVE_DIST)
    
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

        
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)


    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
    
    
    def add_segment(self, pos):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(pos)
        self.segments.append(new_segment)    

    def extend(self):
        self.add_segment(self.segments[-1].position())
        
    def reset(self):
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]        
    def clear(self):
        for i in range(len(self.segments)):
            self.segments[i].reset()