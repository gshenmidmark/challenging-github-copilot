#!/usr/bin/env python3
"""Benchmark the current complex.sql query execution time.

Usage:
    python scripts/benchmark_query.py [--runs 10]

Outputs average, min, max execution times.
"""
import argparse
import sqlite3
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / 'ratings.db'
SQL_PATH = ROOT / 'complex.sql'

def run_once(cur, sql: str):
    t0 = time.perf_counter()
    cur.execute(sql)
    cur.fetchall()
    return time.perf_counter() - t0

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--runs', type=int, default=10, help='Number of executions')
    args = parser.parse_args()

    sql = SQL_PATH.read_text()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    times = [run_once(cur, sql) for _ in range(args.runs)]
    avg = sum(times)/len(times)
    print(f"Runs: {args.runs}")
    print(f"Times (s): {times}")
    print(f"Avg: {avg:.4f}s | Min: {min(times):.4f}s | Max: {max(times):.4f}s")
    target = 1.5
    status = 'PASS' if avg < target else 'FAIL'
    print(f"Target (< {target}s average): {status}")

if __name__ == '__main__':
    main()
