# Find product of first N natural numbers

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  # Your logic here
  def rec(a):
    if a == n:
      return a
    return a * rec(a+1)

  print(rec(1))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()