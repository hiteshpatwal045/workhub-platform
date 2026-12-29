# Print numbers from 1 to N

import sys

input = sys.stdin.readline


def solve():
  # Take input
  n = int(input())

  def rec(n):
    if n == 0:
      return
    rec(n-1)
    print(n,end =" ")

  # Your logic here
  rec(n)


def main():
  # t = int(input())

  # for _ in range(t):
  #   solve()
  solve()

if __name__ == "__main__":
  main()