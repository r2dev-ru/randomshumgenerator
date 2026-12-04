import os
from utils.noise import noiseImg


def main():
  while True:
    a = input("Generate photo? [y/n]: ").strip().lower()
    if a == "y":
      filename = noiseImg()
      os.startfile(filename)
    elif a == "n":
      break


if __name__ == "__main__":
  main()
