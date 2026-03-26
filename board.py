import pygame
from constants import *
from piece import Piece

class Board:
    def __init__(self):
        self.board = []
        self.create_board()
        self.selected_piece = None
        self.red_left = self.white_left = 12
        self.red_kings = self.white_kings = 0

    def draw_squares(self, win):
        win.fill(WHITE)
        for row in range(ROWS):
            for col in range(row % 2, ROWS, 2):
                pygame.draw.rect(win, BLACK, (row*SQUARE_SIZE, col*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
    
    def get_piece(self, row, col):
        
        return self.board[row][col]

    def create_board(self):
        for row in range(ROWS):
            self.board.append([])
            for col in range(COLS):
                if col % 2 == ((row + 1) % 2):
                    if row < 3:
                        self.board[row].append(Piece(row, col, TAN))
                    elif row > 4:
                        self.board[row].append(Piece(row, col, RED))
                    else:
                        self.board[row].append(0)
                else:
                    self.board[row].append(0)

    def draw(self, win):
        self.draw_squares(win)
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0:
                    piece.calc_pos()
                    piece.draw(win)

    def move(self, piece, row, col):
        self.board[piece.row][piece.col], self.board[row][col] = self.board[row][col], self.board[piece.row][piece.col]
        piece.move(row, col)
        
        if row == ROWS - 1 or row == 0:
            piece.make_king()
            if piece.color == RED:
                self.red_kings += 1
            else:
                self.white_kings += 1

    def get_all_moves(self, color):
        moves = {}
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0 and piece.color == color:
                    moves.update(self.get_valid_moves(piece))
        return moves

    def get_valid_moves(self, piece):
        moves = {}
        left = piece.col - 1
        right = piece.col + 1
        row = piece.row
        if piece.color == RED or piece.king:
            moves.update(self._traverse_left(row - 1, max(row - 3, -1), -1, piece.color, left))
            moves.update(self._traverse_right(row - 1, max(row - 3, -1), -1, piece.color, right))
        if piece.color == TAN or piece.king:
            moves.update(self._traverse_left(row + 1, min(row + 3, ROWS), 1, piece.color, left))
            moves.update(self._traverse_right(row + 1, min(row + 3, ROWS), 1, piece.color, right))
        
        return moves

    """def get_all_jumps(self, color):
        jumps = {}
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0 and piece.color == color:
                    jumps.update(self.get_valid_jumps(piece))
        return jumps"""	

    """ def get_valid_jumps(self, piece):
        moves = {}
        col=piece.col
        row = piece.row
        if piece.color==RED or piece.king:
            if col-2>=0:
                if self.board[row-1][col-1]!=0 and self.board[row-1][col-1].color!=piece.color and self.board[row-2][col-2]==0:
                    moves[(row-2,col-2)]=[(row-1,col-1)]
                    moves.update(self.get_valid_jumps(self.get_piece(row-2,col-2)))
            if col+2<COLS:
                if self.board[row-1][col+1]!=0 and self.board[row-1][col+1].color!=piece.color and self.board[row-2][col+2]==0:
                    moves[(row-2,col+2)]=[(row-1,col+1)]
                    moves.update(self.get_valid_jumps(self.get_piece(row-2,col+2)))
        if piece.color==TAN or piece.king:
            if col-2>=0:
                if self.board[row+1][col-1]!=0 and self.board[row+1][col-1].color!=piece.color and self.board[row+2][col-2]==0:
                    moves[(row+2,col-2)]=[(row+1,col-1)]
                    moves.update(self.get_valid_jumps(self.get_piece(row-2,col+2)))
            if col+2<COLS:
                if self.board[row+1][col+1]!=0 and self.board[row+1][col+1].color!=piece.color and self.board[row+2][col+2]==0:
                    moves[(row+2,col+2)]=[(row+1,col+1)]
                    moves.update(self.get_valid_jumps(self.get_piece(row-2,col+2)))
        return moves"""

    def _traverse_left(self, start, stop, step, color, left, skipped=None):
        if skipped is None:
            skipped = []
        moves = {}
        last = []
        for r in range(start, stop, step):
            if left < 0:
                break
            
            current = self.board[r][left]
            if current == 0:
                if skipped and not last:
                    break
                elif skipped:
                    moves[(r, left)] = last + skipped
                else:
                    moves[(r, left)] = last
                if last:
                    if step == -1:
                        row = max(r - 3, 0)
                    else:
                        row = min(r + 3, ROWS)
                    moves.update(self._traverse_left(r + step, row, step, color, left - 1, skipped=last))
                    moves.update(self._traverse_right(r + step, row, step, color, left + 1, skipped=last))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            
            left -= 1
        
        return moves


    def _traverse_right(self, start, stop, step, color, right, skipped=None):
        if skipped is None:
            skipped = []
        moves = {}
        last = []
        
        for r in range(start, stop, step):
            if right >= COLS:
                break
            
            current = self.board[r][right]
            if current == 0:
                if skipped and not last:
                    break
                elif skipped:
                    moves[(r, right)] = last + skipped
                else:
                    moves[(r, right)] = last
                if last:
                    if step == -1:
                        row = max(r - 3, 0)
                    else:
                        row = min(r + 3, ROWS)
                    moves.update(self._traverse_left(r + step, row, step, color, right - 1, skipped=last))
                    moves.update(self._traverse_right(r + step, row, step, color, right + 1,skipped=last))
                break
            elif current.color == color:
                break
            else:
                last = [current]
            
            right += 1
        return moves

    def remove(self, pieces):
        for piece in pieces:
            self.board[piece.row][piece.col] = 0
            if piece != 0:
                if piece.color == TAN:
                    self.red_left -= 1
                else:
                    self.white_left -= 1

    def winner(self):
        if self.red_left <= 0:
            return TAN
        elif self.white_left <= 0:
            return RED
        return None

    def get_state(self):
        state = []
        for row in self.board:
            for piece in row:
                if piece == 0:
                    state.append(0)
                else:
                    if piece.color == TAN:
                        if piece.king:
                            state.append(2)
                        else:
                            state.append(1)
                    else:
                        if piece.king:
                            state.append(-2)
                        else:
                            state.append(-1)
        return state


    def is_movable(self,piece):
        if self.get_valid_moves(piece):
            return True
        return False
    
    def distance_to_king(self,piece):
        if piece.color==RED:
                return piece.row
        else:
            return  ROWS-piece.row

    def is_protected(self,piece):
        row=piece.row
        col=piece.col
        if piece.color==RED:
            if row+1<ROWS:
                if col-1>=0 and col+1<COLS:
                    piece1=self.board[row+1][col-1]
                    piece2=self.board[row+1][col+1]
                    if piece1!=0 and piece1.color==RED and piece2!=0 and piece2.color==RED:
                        return True
        else:
            if row-1>=0:
                if col-1>=0 and col+1<COLS:
                    piece1=self.board[row-1][col-1]
                    piece2=self.board[row-1][col+1]
                    if piece1!=0 and piece1.color==TAN and piece2!=0 and piece2.color==TAN:
                        return True

    def heuristic(self):
        player_pieces = 0
        player_kings = 0
        opponent_pieces = 0
        opponent_kings = 0
        player_central_pieces = 0
        player_edge_pieces = 0
        player_pieces_in_last_row = 0
        opponent_central_pieces = 0
        opponent_edge_pieces = 0
        opponent_pieces_in_last_row = 0
        player_kings_in_edge=0
        opponent_kings_in_edge=0
        player_movable_pieces=0
        opponent_movable_pieces=0
        player_pieces_near_to_become_king=0
        opponent_pieces_near_to_become_king=0
        player_protected_pieces=0
        opponent_protected_pieces=0
        

        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0:
                    if piece.color == TAN:
                        player_pieces += 1
                        if piece.king:
                            player_kings += 1
                        if (row == 3 or row == 4) and (col == 3 or col == 4):
                            player_central_pieces += 1
                        if row == 0 or row == 7:
                            player_pieces_in_last_row += 1
                        if (col == 0 or col == 7) and not piece.king:
                            player_edge_pieces += 1
                        if (col == 0 or col == 7) and piece.king:
                            player_kings_in_edge+=1
                        if self.is_movable(piece):
                            player_movable_pieces+=1
                        if not piece.king:
                            if self.distance_to_king(piece)<=2:
                                player_pieces_near_to_become_king+=1
                        if self.is_protected(piece):
                            player_protected_pieces+=1
                    else:
                        opponent_pieces += 1
                        if piece.king:
                            opponent_kings += 1
                        if (row == 3 or row == 4) and (col == 3 or col == 4):
                            opponent_central_pieces += 1
                        if row == 0 or row == 7:
                            opponent_pieces_in_last_row += 1
                        if (col == 0 or col == 7) and not piece.king:
                            opponent_edge_pieces += 1
                        if (col == 0 or col == 7) and piece.king:
                            opponent_kings_in_edge+=1
                        if self.is_movable(piece):
                            opponent_movable_pieces+=1
                        if self.distance_to_king(piece)<=2:
                            opponent_pieces_near_to_become_king+=1
                        if self.is_protected(piece):
                            opponent_protected_pieces+=1

        player_weight = 1
        opponent_weight = -1
        king_weight = 2
        central_weight = 0.5
        edge_weight = 0.5
        last_row_weight = 0.5
        movable_weight=0.25
        near_king_weight=0.25
        protected_weight=0.5
        score =(
        player_weight * player_pieces +
        player_weight * player_kings * king_weight +
        player_weight * player_kings_in_edge*king_weight+
        central_weight * player_central_pieces +
        edge_weight * player_edge_pieces +
        last_row_weight * player_pieces_in_last_row +
        movable_weight*player_movable_pieces*player_weight+
        player_weight*player_pieces_near_to_become_king*near_king_weight+
        player_weight*player_protected_pieces*protected_weight+
        opponent_weight * opponent_kings_in_edge*king_weight+
        opponent_weight * opponent_pieces +
        opponent_weight * opponent_kings * king_weight +
        opponent_weight*central_weight * opponent_central_pieces +
        opponent_weight*edge_weight * opponent_edge_pieces +
        opponent_weight*last_row_weight * opponent_pieces_in_last_row+
        opponent_weight * opponent_movable_pieces*movable_weight+
        opponent_weight*opponent_pieces_near_to_become_king*near_king_weight+
        opponent_weight*opponent_protected_pieces*protected_weight
        )
        return score
        