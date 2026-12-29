# Print multiples of K up to N

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())
  k = int(input())

  def rec(n):
    if n == k-1:
      return
    rec(n - 1)
    if n % k == 0:
      print(n,end=" ")

  # Your logic here
  rec(n)

def main():
  # t = int(input())

  # for _ in range(t):
  solve()

if __name__ == "__main__":
  main()