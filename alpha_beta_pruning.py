import pygame
from constants import *
from copy import deepcopy
from board import *
import time
def read_states(file_path):
    position_table = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                if not line or ":" not in line:
                    continue

                key, value = line.split(":", 1)
                key = key.strip()
                value = value.strip()
                if not key:
                    continue

                try:
                    position_table[key] = float(value)
                except ValueError:
                    continue
    except FileNotFoundError:
        return {}

    return position_table

def minimax(board, maximizing_player, alpha, beta, start_time, time_limit, position_table,current_depth=2):
    if board.winner() is not None:
        return board.heuristic(), board
    
    current_time = time.time()
    elapsed_time = current_time - start_time

    if elapsed_time >= time_limit / (2 ** (current_depth + 1)):
        return board.heuristic(), board
        
    if maximizing_player:
        max_eval = float('-inf')
        best_move = None
        for move in get_all_moves(board, TAN):
            eval, _ = minimax(move, False, alpha, beta, start_time, time_limit,position_table, current_depth + 1)
            if board_to_key(move) in position_table.keys() and eval==position_table[board_to_key(move)]:
                return eval, move
            if eval > max_eval:
                max_eval = eval
                best_move = move
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        if best_move is None:
            return board.heuristic(), None
        return max_eval, best_move
    else:
        min_eval = float('inf')
        best_move = None
        for move in get_all_moves(board, RED):
            eval, _ = minimax(move, True, alpha, beta, start_time, time_limit,position_table, current_depth + 1)
            if board_to_key(move) in position_table.keys() and eval==position_table[board_to_key(move)]:
                return eval, move
            if eval < min_eval:
                min_eval = eval
                best_move = move
            beta = min(beta, eval)
            if beta <= alpha:
                break
        if best_move is None:
            return board.heuristic(), None
        return min_eval, best_move

def board_to_key(board):
    state = board.get_state()
    delimiter = ""
    key = delimiter.join(str(e) for e in state)
    return key

def write_states(file_path, position_table):
    with open(file_path, 'w') as file:
        for key, value in position_table.items():
            file.write(f"{key}:{value}\n")

def get_all_moves(board,player_color):
    moves=[]
    
    for r in range(ROWS):
        for c in range(COLS):
            piece=board.get_piece(r,c)
            if piece!=0 and piece.color==player_color:
                valid_moves=board.get_valid_moves(piece)
                for move,skip in valid_moves.items():
                    temp_board=deepcopy(board)
                    temp_piece=temp_board.get_piece(r,c)
                    new_board=simulate_move(temp_piece,move,temp_board,skip)
                    moves.append(new_board)
    return moves
         

def draw_moves(game,board,piece):
    valid_moves=board.get_valid_moves(piece)
    board.draw(game.win)
    pygame.draw.circle(game.win, GREEN, (piece.x,piece.y), 50, 5)
    game.draw_valid_moves(valid_moves.keys())
    pygame.display.update()

def simulate_move(piece,move,board,skip):
    board.move(piece,move[0],move[1])
    if skip:
        board.remove(skip)
    return board


    