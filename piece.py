from constants import *
class Piece:
    def __init__(self,row,col,color,king=False):
        self.row=row
        self.col=col
        self.color=color
        self.king=False
        self.x=0
        self.y=0
 
    def calc_pos(self):
        self.x=SQUARE_SIZE*self.col+SQUARE_SIZE//2
        self.y=SQUARE_SIZE*self.row+SQUARE_SIZE//2
        
    def make_king(self):
        self.king=True

    def draw(self,win):
        radius=SQUARE_SIZE//3
        pygame.draw.circle(win,BLACK,(self.x,self.y),radius)
        pygame.draw.circle(win,self.color,(self.x,self.y),radius-3)
        if self.king:
            win.blit(CROWN,(self.x- CROWN.get_width()//2,self.y-CROWN.get_height()//2))

    def move(self,row,col):
        self.row=row
        self.col=col
        self.calc_pos() 
           
    