# Find the second-smallest element

import sys
input = sys.stdin.readline

class Pair:
  def __init__(self, a, b):
    self.a = a
    self.b = b

def solve():
  # Take input
  n = int(input())

  p = Pair(float('inf'), float('inf'))
  # 1 2 2 4 3 5 5
  def rec(ind) -> None:
    if ind >= n:
      return

    if p.a > arr[ind]:
      p.b = p.a
      p.a = arr[ind]
    elif p.b > arr[ind] and p.a != arr[ind]:
      p.b = arr[ind]

    rec(ind+1)

  # Your logic here
  arr = list(map(int, input().split()))
  rec(0)
  print(-1) if p.b == float('-inf') else print(p.b)


def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()