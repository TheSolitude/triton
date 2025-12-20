import time
import copy

BOARD_SIZE = 5
WIN_LENGTH = 4
EMPTY = 0
P1 = 1  # AI 1 (X)
P2 = 2  # AI 2 (O)

def check_win(board, p):
    # Optimized win check for CPU
    for i in range(25):
        r, c = i // 5, i % 5
        # Horizontal
        if c <= 1 and board[i]==board[i+1]==board[i+2]==board[i+3]==p: return True
        # Vertical
        if r <= 1 and board[i]==board[i+5]==board[i+10]==board[i+15]==p: return True
        # Diag Down-Right
        if r <= 1 and c <= 1 and board[i]==board[i+6]==board[i+12]==board[i+18]==p: return True
        # Diag Up-Right
        if r >= 3 and c <= 1 and board[i]==board[i-4]==board[i-8]==board[i-12]==p: return True
    return False

def evaluate(board):
    # Static evaluation: Center is king, blocking is queen
    score = 0
    center_bonus = [0,0,0,0,0, 0,5,5,5,0, 0,5,10,5,0, 0,5,5,5,0, 0,0,0,0,0]
    for i in range(25):
        if board[i] == P2: score += center_bonus[i]
        if board[i] == P1: score -= center_bonus[i]
    return score

def get_moves(board):
    # Move ordering: Check center moves first to maximize pruning
    moves = [i for i in range(25) if board[i] == EMPTY]
    moves.sort(key=lambda x: abs(x//5 - 2) + abs(x%5 - 2))
    return moves

def alpha_beta(board, depth, alpha, beta, maximizing):
    # Base cases: Win, Loss, or Depth Limit
    if check_win(board, P2): return 10000 + depth
    if check_win(board, P1): return -10000 - depth
    if depth == 0 or EMPTY not in board: return evaluate(board)

    if maximizing:
        max_eval = -float('inf')
        for m in get_moves(board):
            board[m] = P2
            eval = alpha_beta(board, depth - 1, alpha, beta, False)
            board[m] = EMPTY
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha: break # The Prune
        return max_eval
    else:
        min_eval = float('inf')
        for m in get_moves(board):
            board[m] = P1
            eval = alpha_beta(board, depth - 1, alpha, beta, True)
            board[m] = EMPTY
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha: break # The Prune
        return min_eval

def get_best_move(board, player, depth):
    best_score = -float('inf') if player == P2 else float('inf')
    best_m = -1
    alpha, beta = -float('inf'), float('inf')
    
    for m in get_moves(board):
        board[m] = player
        score = alpha_beta(board, depth - 1, alpha, beta, player == P1)
        board[m] = EMPTY
        
        if player == P2:
            if score > best_score:
                best_score, best_m = score, m
            alpha = max(alpha, score)
        else:
            if score < best_score:
                best_score, best_m = score, m
            beta = min(beta, score)
    return best_m

def watch_ai_battle(depth1, depth2):
    board = [EMPTY] * 25
    chars = {0: ".", 1: "X", 2: "O"}
    
    print(f"--- BATTLE START: AI(X, Depth {depth1}) vs AI(O, Depth {depth2}) ---")
    
    for turn in range(25):
        # Determine current player
        curr_p = P1 if turn % 2 == 0 else P2
        d = depth1 if curr_p == P1 else depth2
        
        # AI calculates
        start = time.time()
        move = get_best_move(board, curr_p, d)
        board[move] = curr_p
        
        # Print update
        print(f"\nTurn {turn+1}: AI {'X' if curr_p==P1 else 'O'} plays {chr(97+move%5)}{5-move//5} ({time.time()-start:.2f}s)")
        # Render board
        for r in range(5):
            print(" ".join(chars[board[r*5+c]] for c in range(5)))
            
        if check_win(board, curr_p):
            print(f"\n--- VICTORY FOR AI {'X' if curr_p==P1 else 'O'}! ---")
            return
    print("\n--- STALEMATE (DRAW) ---")

if __name__ == "__main__":
    # You can change these depths! 
    # Try (2, 6) to see if a weak AI can survive against a strong one.
    watch_ai_battle(depth1=5, depth2=6)
