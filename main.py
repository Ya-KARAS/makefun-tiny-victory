#!/usr/bin/env python3
"""Writes the entry sentence to /output/entry.txt."""

SENTENCE = "The jar opened on the first try, and I have already added 'professional jar opener' to my résumé."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
