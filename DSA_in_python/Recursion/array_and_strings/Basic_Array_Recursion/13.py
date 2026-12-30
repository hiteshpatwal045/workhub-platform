# Find average of array elements

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  # 1 2 3
  def rec(ind):
    if ind >= n:
      return 0
    return arr[ind]/n + rec(ind+1)


  # Your logic here
  arr = list(map(int, input().split()))

  print(rec(0))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()