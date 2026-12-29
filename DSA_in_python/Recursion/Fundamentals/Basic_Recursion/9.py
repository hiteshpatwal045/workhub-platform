# Print a number N exactly K times

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())
  k = int(input())

  def rec(k):
    if k == 0:
      return
    print(n,end=" ")
    rec(k-1)

  # Your logic here
  rec(k)

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()