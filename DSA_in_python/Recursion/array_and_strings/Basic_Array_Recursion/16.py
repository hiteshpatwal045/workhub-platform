# Find the first element using recursion

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  def rec(ind):
    if ind == 0:
      return arr[ind]

    return rec(ind-1)

  # Your logic here
  arr = list(map(int, input().split()))

  print(rec(n))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()