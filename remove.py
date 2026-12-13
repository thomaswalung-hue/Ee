#!/usr/bin/env python3
"""
Remove leading numbering from each line in a text file.
Usage: python remove_numbers.py input.txt output.txt
If no output is given, prints to stdout.
"""

import sys
import re

def clean_line(line):
    # Remove leading digits, a dot, and following whitespace
    return re.sub(r'^\d+\.\s+', '', line).rstrip('\n')

def main():
    if len(sys.argv) < 2:
        print("Usage: python remove_numbers.py <input_file> [output_file]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    cleaned = [clean_line(line) for line in lines]

    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(cleaned))
        print(f"Cleaned URLs saved to {output_file}")
    else:
        print('\n'.join(cleaned))

if __name__ == '__main__':
    main()