# Find maximum, minimum salary and count even, odd elements

import sys

input = sys.stdin.readline

def solve():
  # Take input
  n = int(input())

  def rec(ind):
    nonlocal max_ele, min_ele, even_ele, odd_ele
    if ind >= n:
      return
    max_ele = max(max_ele,arr[ind])
    min_ele = min(min_ele,arr[ind])
    if arr[ind] % 2 == 0: even_ele += 1
    else : odd_ele += 1
    rec(ind+1)

  # Your logic here
  arr = list(map(int, input().split()))
  max_ele, min_ele, even_ele, odd_ele = float('-inf'), float('inf'), 0, 0

  rec(0)

  print(f"Max_Element = {max_ele}")
  print(f"Min_Element = {min_ele}")
  print(f"Even_Element = {even_ele}")
  print(f"Odd_Element = {odd_ele}")

def main():
  # t = int(input())

  # for _ in range(t):
    solve()

if __name__ == "__main__":
  main()