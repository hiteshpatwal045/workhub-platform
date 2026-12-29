# Calculate a^b

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n1 = int(input())
  n2 = int(input())

  # Your logic here
  def rec(n2):
    if n2 == 0:
      return 1

    return n1 * rec(n2-1)

  print(rec(n2))

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()