# Find sum of cubes of first N numbers

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  # Your logic here
  def rec(n):
    if n == 0:
      return 0
    return (n*n*n) + rec(n-1)

  print(rec(n))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()
