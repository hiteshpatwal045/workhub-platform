# Print a character K times

import sys

input = sys.stdin.readline

def solve():
  # Take input
  ch = input().strip()
  n = int(input())

  def rec(n):
    if n == 0:
      return
    print(ch,end=" ")
    rec(n-1)

  # Your logic here
  rec(n)

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()