"""
main.py — Entry point for this experiment.

Copy this template to start a new experiment. Modify main() to run your code.
"""


def main():
    amount = input()
    amount = float(amount)
    tip = input()
    per = int(tip)/100
    total = amount*per
    print(total)

if __name__ == "__main__":
    main()