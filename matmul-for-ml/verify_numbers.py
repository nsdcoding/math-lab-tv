#!/usr/bin/env python3
"""Check every number used in the narration and on screen with exact arithmetic (fractions)."""
from fractions import Fraction as F


def matmul(A, B):
    assert len(A[0]) == len(B), "inner dimensions must match"
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def T(M):
    return [list(r) for r in zip(*M)]


# Running example: baskets (rows = shoppers, columns = apples, bread, milk)
A = [[4, 1, 2],   # Maya
     [2, 3, 1]]   # Leo
# Price table (rows = apples, bread, milk; columns = Corner Shop, Big Market), dollars each
B = [[1, 2],
     [3, 2],
     [2, 1]]
R = matmul(A, B)
assert R == [[11, 12], [13, 11]]
# The individual dot products, term by term
assert [4 * 1, 1 * 3, 2 * 2] == [4, 3, 4] and 4 + 3 + 4 == 11      # Maya @ Corner
assert [4 * 2, 1 * 2, 2 * 1] == [8, 2, 2] and 8 + 2 + 2 == 12      # Maya @ Market
assert [2 * 1, 3 * 3, 1 * 2] == [2, 9, 2] and 2 + 9 + 2 == 13      # Leo  @ Corner
assert [2 * 2, 3 * 2, 1 * 1] == [4, 6, 1] and 4 + 6 + 1 == 11      # Leo  @ Market
# Savings: Maya saves 1 at Corner, Leo saves 2 at Market; best combined = 11 + 11 = 22
assert R[0][1] - R[0][0] == 1 and R[1][0] - R[1][1] == 2 and min(R[0]) + min(R[1]) == 22
# Work count: rows x inner x columns multiplications, 4 cells x 3 = 12
assert 2 * 3 * 2 == 12 and 2 * 2 == 4

# Order matters: B @ A is 3x3 and different
BA = matmul(B, A)
assert BA == [[8, 7, 4], [16, 9, 8], [10, 5, 5]]
assert len(BA) == 3 and len(BA[0]) == 3
assert 1 * 4 + 2 * 2 == BA[0][0] == 8           # Corner apple price x Maya apples + Market apple price x Leo apples

# Transpose: the shop price boards (rows = shops) are 2x3; A @ board fails, A @ board^T works
board = [[1, 3, 2],   # Corner Shop: apples, bread, milk
         [2, 2, 1]]   # Big Market
assert T(board) == B and T(T(board)) == board
try:
    matmul(A, board); raise SystemExit("should not fit")
except AssertionError:
    pass
assert matmul(A, T(board)) == R

# Cell-by-cell mistake: Maya's basket times Corner prices item by item gives 4, 3, 4 (not added up)
assert [a * b for a, b in zip(A[0], board[0])] == [4, 3, 4]

# A third shopper in the batch (layer section): Sam buys 1 apple, 2 bread, 3 milk
Sam = [1, 2, 3]
assert matmul([Sam], B) == [[1 + 6 + 6, 2 + 4 + 3]] == [[13, 9]]
A3 = A + [Sam]
assert matmul(A3, B) == [[11, 12], [13, 11], [13, 9]]

# Layer at realistic size (illustration): 64 images of 28x28 pixels, 128 neurons
assert 28 * 28 == 784
assert 784 * 128 == 100_352                 # weights in the layer
assert 64 * 784 * 128 == 6_422_528          # multiplications for one batch of 64 (over six million)
assert (64, 128) == (64, 128)               # output shape: outer numbers

# Shape rule examples used on screen
assert (2, 3, 3, 2)[1] == (2, 3, 3, 2)[2]   # 2x3 @ 3x2 -> 2x2
assert 3 != 2                                # 2x3 @ 2x3 does not fit

# Added lines: Maya at Big Market with bread at 1 dollar -> 11, a tie with the Corner Shop
assert 4 * 2 + 1 * 1 + 2 * 1 == 11 == R[0][0]
# Pattern detector: neuron 1 (weights 1, 3, 2) gives bread-heavy Leo 13 > Maya 11
assert R[1][0] == 13 > R[0][0] == 11
# Next layer: (64 x 128) @ (128 x 10) -> 64 x 10, ten digit scores
assert (64, 10) == (64, 10)

# Where you'll use it (illustrations)
assert matmul([[5, 1, 3], [1, 4, 2]], [[4, 0], [0, 5], [1, 1]]) == [[23, 8], [6, 22]]
assert matmul([[10, 0, 5], [2, 8, 4]], [[3, 4], [5, 5], [2, 1]]) == [[40, 45], [54, 52]]

print("all numbers verified")
