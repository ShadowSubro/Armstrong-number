# Armstrong Number Checker

This repository contains a simple Python script
(`armstrong_number_checker.py`) that checks whether a given number is an
**Armstrong number**.

## 🚀 What is an Armstrong Number?

An Armstrong number (also known as a narcissistic number) is a number
that is equal to the sum of its own digits each raised to the power of
the number of digits.

For example:

-   **153** is an Armstrong number because\
    `1³ + 5³ + 3³ = 153`

## 🧠 How the Script Works

1.  Takes a number as input from the user\
2.  Converts it into a string to access digits\
3.  Cubes each digit and sums the values\
4.  Compares the sum with the original number\
5.  Prints whether it *is* or *is not* an Armstrong number

## 📂 File Structure

    .
    ├── armstrong_number_checker.py
    └── .gitattributes

## ▶️ Usage

Run the script using Python:

``` bash
python armstrong_number_checker.py
```

Enter any positive integer when prompted and the script will display the
result.

## ✨ Example

    Enter a number to check armstrong number: 153
    153 is an armstrong number.

## 🛠️ Requirements

-   Python 3.x (no external libraries needed)

## 📜 License

This project is licensed under the MIT License.
