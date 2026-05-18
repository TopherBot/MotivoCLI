#!/usr/bin/env python3
"""MotivoCLI – print a random motivational quote.

A tiny, zero‑dependency utility that gives you a quick boost.
"""
import random

_QUOTES = [
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Dream big and dare to fail. – Norman Vaughan",
    "Keep going. Everything you need will come at the perfect time.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. – Winston Churchill",
]


def main():
    print(random.choice(_QUOTES))


if __name__ == "__main__":
    main()
