# Count digits in a number

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  # Your logic here
  def rec(n):
    if n == 0:
      return 0
    return 1 + rec(n//10)

  print(rec(n))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()