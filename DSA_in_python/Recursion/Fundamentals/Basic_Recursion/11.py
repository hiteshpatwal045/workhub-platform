# Find sum of first N natural numbers

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  def rec(a) -> int:
    if a >= n+1:
      return 0
    return a + rec(a + 1)

  # Your logic here
  print(rec(0))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()