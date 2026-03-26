# Checkers with Minimax and Alpha-Beta Pruning

This project is a desktop checkers game built with `pygame` where a human plays against an AI opponent.  
The AI decision system is the core of the project and is implemented using **Minimax** with **Alpha-Beta Pruning**, enhanced with a simple persisted state table.

## Project Overview

- Human player controls `RED` pieces.
- AI controls `TAN` pieces.
- Board and rules are implemented in object-oriented Python modules.
- AI searches possible future moves and selects the move with the best evaluated outcome.

## Tech Stack

- Python 3.1
- `pygame`

## Run the Project

1. Install dependency:

```bash
pip install pygame
```

2. Start game:

```bash
python main.py
```

## File Structure

- `main.py` - main game loop, user input, triggers AI turn
- `game.py` - game state, turn management, move execution
- `board.py` - board representation, legal move generation, captures, heuristic evaluation
- `piece.py` - piece model and drawing logic
- `alpha_beta_pruning.py` - minimax search, alpha-beta pruning, move simulation, state-table I/O
- `constants.py` - board dimensions, colors, assets, file paths
- `assets/crown.png` - king icon
- `previous_moves.txt` - persisted board-state evaluations

## How AI Selects the Next Move

When it is the AI turn (`TAN`), `main.py` calls:

```python
value, new_board = minimax(game.get_board(), True, float('-inf'), float('inf'), time.time(), 3, position_table)
```

The AI then applies `new_board` as its selected move.

### 1) Minimax Strategy (Core Decision Logic)

`minimax` recursively explores future board states:

- **Maximizing player**: AI (`TAN`) tries to maximize score.
- **Minimizing player**: Human (`RED`) tries to minimize score.
- Each recursive level simulates one move by alternating players.

At each state:

- If a terminal condition is reached, the board is evaluated.
- Otherwise, all legal moves are generated, simulated, and recursively scored.
- The best score (max or min depending on turn) is propagated upward.

This lets the AI choose a move based on predicted future outcomes, not only immediate gain.

### 2) Alpha-Beta Pruning (Search Optimization)

The implementation tracks:

- `alpha`: best guaranteed score for maximizing player so far
- `beta`: best guaranteed score for minimizing player so far

During search:

- Maximizing branch updates `alpha = max(alpha, eval)`
- Minimizing branch updates `beta = min(beta, eval)`
- If `beta <= alpha`, the branch is **pruned** (skipped), because it cannot improve the final decision.

This preserves minimax correctness while reducing the number of explored branches and improving runtime.

### 3) Move Generation and Simulation

In `alpha_beta_pruning.py`:

- `get_all_moves(board, player_color)` scans all pieces for a player
- legal moves are fetched using `board.get_valid_moves(piece)`
- each move is applied on a deep-copied board (`simulate_move`) to create child states

These child states form the search tree used by minimax.

### 4) Board Evaluation (Heuristic Function)

When search stops (terminal state or time condition), scoring comes from `Board.heuristic()` in `board.py`.

The heuristic combines several weighted features, including:

- piece count and king count
- center control
- edge positioning
- pieces in back row
- movable pieces
- pieces near promotion
- protected pieces

Positive score favors AI (`TAN`), negative score favors opponent (`RED`).

### 5) Time-Aware Cutoff

Search includes a time-based cutoff:

- `start_time` is passed into recursion
- recursion stops when elapsed time exceeds a depth-adjusted threshold
- when cutoff triggers, current board is heuristically evaluated

This keeps AI responsive and avoids overly long turns.

### 6) Persisted Position Table

The project stores evaluated board states in `previous_moves.txt`:

- loaded at startup with `read_states`
- accessed using a serialized board key from `board_to_key`
- updated during play and saved on exit with `write_states`

This acts as a lightweight transposition memory and can help reuse previously computed evaluations.

## Game Rules Implemented

- diagonal movement on dark squares
- captures and multi-step capture traversal
- king promotion at opposite edge
- winner detection when one side has no pieces left

## Short Improvement Roadmap

- enforce/clarify mandatory-capture rule behavior
- add difficulty levels (depth/time presets)
- add unit tests for move generation and heuristic correctness
- improve state serialization robustness (clear delimiters/hashing)

