"""Hello, 2027!
A new year, a new journey.
Author: Yuhong"""

from datetime import date

new_year = date(2027, 1, 1)

wishes = (
    "Stay curious.",
    "Keep swimming.",
    "Love what I do.",
    "Be kind to myself.",
    "Have the courage to love and be loved."
)

def main():

    print(f"Hello, {new_year.year}!")
    print("A new year, a new journey.\n")

    for wish in wishes:
        print(wish)

    self_worth = True  # Always, unconditionally.

if __name__ == "__main__":
    main()