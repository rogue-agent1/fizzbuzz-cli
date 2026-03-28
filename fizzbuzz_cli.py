#!/usr/bin/env python3
"""fizzbuzz_cli - Configurable FizzBuzz with custom rules."""
import sys, json

def fizzbuzz(n, rules=None):
    if not rules: rules = [(3,'Fizz'),(5,'Buzz')]
    results = []
    for i in range(1, n+1):
        s = ''.join(word for div, word in rules if i % div == 0)
        results.append(s or str(i))
    return results

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: fizzbuzz_cli.py N [--rules 3:Fizz,5:Buzz,7:Jazz] [--json]"); return
    n = int(args[0])
    rules = None
    if '--rules' in args:
        rules = []
        for r in args[args.index('--rules')+1].split(','):
            d, w = r.split(':')
            rules.append((int(d), w))
    results = fizzbuzz(n, rules)
    if '--json' in args: print(json.dumps(results))
    else:
        for r in results: print(r)

if __name__ == '__main__': main()
