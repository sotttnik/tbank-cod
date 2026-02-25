import sys
from collections import defaultdict

def solve():
    data = sys.stdin.read().split('\n')
    K = int(data[0].strip())
    raw_words = []
    for i in range(1, len(data)):
        if data[i] == '':
            break
        raw_words.extend(data[i].split())
    words = []
    for w in raw_words:
        n = ''.join(c for c in w.lower() if c.isalpha() or c == "'")
        if n:
            words.append(n)
    if not words:
        return
    unique = set(words)
    parent = {w: w for w in unique}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
    by_len = defaultdict(list)
    for w in unique:
        if len(w) > 1:
            by_len[len(w)].append(w)
    for length, ws in by_len.items():
        buckets = defaultdict(list)
        for w in ws:
            for i in range(length):
                key = (i, w[:i] + w[i + 1:])
                buckets[key].append(w)
        for bucket in buckets.values():
            for j in range(1, len(bucket)):
                union(bucket[0], bucket[j])
    for w in unique:
        if len(w) > 1:
            if w + 'e' in unique:
                union(w, w + 'e')
            if w + 's' in unique:
                union(w, w + 's')
    groups = defaultdict(set)
    for w in unique:
        groups[find(w)].add(w)
    rep = {}
    for root, members in groups.items():
        r = min(members)
        for w in members:
            rep[w] = r
    freq = defaultdict(int)
    for i, w in enumerate(words):
        r = rep[w]
        left = max(0, i - K)
        right = min(len(words) - 1, i + K)
        for j in range(left, right + 1):
            if j != i and rep[words[j]] == r:
                freq[r] += 1
                break
    result = sorted(freq.items(), key=lambda x: (-x[1], x[0]))
    for r, c in result:
        print(f"{r}: {c}")

solve()
