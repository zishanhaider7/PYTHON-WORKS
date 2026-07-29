import argparse as ar

parser = ar.ArgumentParser()

parser.add_argument("operator")

parser.add_argument("num1",type=int)
parser.add_argument("num2",type=int)

args=parser.parse_args()

if args.operator == "add":
    print(args.num1 + args.num2)

if args.operator == "sub":
    print(args.num1 - args.num2)

