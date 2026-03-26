
import pygame
from constants import *
from board import *
from game import Game
from alpha_beta_pruning import minimax,write_states,board_to_key,read_states
import pygame.font
import time
FPS = 60

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Checkers")
position_table=read_states(FILE_PATH)

def get_row_col_from_mouse(pos):
    x,y=pos
    row=y//SQUARE_SIZE
    col=x//SQUARE_SIZE
    return row,col


"""def draw_button(button, text):
    pygame.draw.rect(WIN, BLACK, button)
    font = pygame.font.Font(None, 32) 
    button_text = font.render(text, True, WHITE)
    WIN.blit(button_text, (button.x + button.width // 2 - button_text.get_width() // 2, button.y + button.height // 2 - button_text.get_height() // 2))

def loading_screen():
    run = True
    clock = pygame.time.Clock()
    pygame.font.init()
    font = pygame.font.SysFont('arial', 32)

    text = font.render('Choose whether capturing should be optional or not', True, (0, 0, 0))

    button_width, button_height = 200, 50
    button1 = pygame.Rect(WIDTH // 2 - button_width // 2, HEIGHT // 2 - button_height, button_width, button_height)
    button2 = pygame.Rect(WIDTH // 2 - button_width // 2, HEIGHT // 2 + button_height, button_width, button_height)

    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if button1.collidepoint(pos):
                    optional_eating=True
                    main(optional_eating)
                elif button2.collidepoint(pos):
                    optional_eating=False
                    main(optional_eating)

        WIN.fill(WHITE)
        text_x = WIDTH // 2 - text.get_width() // 2
        text_y = HEIGHT // 2 - text.get_height() // 2 - button_height - 20
        WIN.blit(text, (text_x, text_y))
        draw_button(button1, "DA")
        draw_button(button2, "NE")
        pygame.display.update()"""

def main():
    run=True
    clock=pygame.time.Clock()
    game=Game(WIN)
    
    while run:
        clock.tick(FPS)
        winner = game.winner()
        if winner is not None:
            if winner == RED:
                print("You won!")
            elif winner == TAN:
                print("The opponent won!")
            run=False
        
        if game.turn==TAN:
            value, new_board=minimax(game.get_board(),True,float('-inf'),float('inf'),time.time(),3,position_table)  
            if new_board is None:
                print("You won! The opponent has no valid move.")
                run=False
            else:
                position_table[board_to_key(new_board)]=value
                game.opponent_move(new_board)
            
        for event in pygame.event.get():
            
            if event.type==pygame.QUIT:
                run=False
                
            if event.type==pygame.MOUSEBUTTONDOWN:
                pos=pygame.mouse.get_pos()
                row,col=get_row_col_from_mouse(pos)
                game.select(row, col)
               
                
                               
        game.update()
    write_states(FILE_PATH,position_table)
    pygame.quit()



if __name__ == "__main__":
    main()
    
