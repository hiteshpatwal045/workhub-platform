# Print array elements in reverse

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  def rec(ind):
    if ind < 0:
      return
    print(arr[ind],end=" ")
    rec(ind-1)


  # Your logic here
  arr = list(map(int,input().split()))

  rec(n-1)


def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()