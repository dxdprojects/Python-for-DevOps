import argparse

parse = argparse.ArgumentParser()

parse.add_argument("name")

args = parse.parse_args()

print("Hello", args.name)