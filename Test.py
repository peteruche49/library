#!/usr/bin/env python3

def main():
    try:
        user_input = input("Enter your age: ").strip()
        user_age = int(user_input)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if user_age == 10:
        print("Age accepted")
    else:
        print("Age not accepted")

if __name__ == "__main__":
    main()