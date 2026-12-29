# Find sum of even numbers up to N

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  # Your logic here
  def rec(num):
    if num <= 0:
      return 0

    if num % 2 == 0:
      return num + rec(num - 1)
    else:
      return rec(num - 1)


  print(rec(n))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()