/**
 * @param {string} s
 * @param {number[][]} pairs
 * @return {string}
 */
var smallestStringWithSwaps = function (s, pairs) {
  const n = s.length;
  const parent = Array.from({ length: n }, (_, i) => i);

  // Find with path compression (iterative, avoids deep recursion)
  const find = (x) => {
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];
      x = parent[x];
    }
    return x;
  };

  const union = (a, b) => {
    const ra = find(a);
    const rb = find(b);
    if (ra !== rb) parent[ra] = rb;
  };

  for (const [a, b] of pairs) union(a, b);

  // Group indices by component root (indices come in increasing order)
  const groups = new Map();
  for (let i = 0; i < n; i++) {
    const root = find(i);
    if (!groups.has(root)) groups.set(root, []);
    groups.get(root).push(i);
  }

  const res = new Array(n);
  for (const indices of groups.values()) {
    const chars = indices.map((i) => s[i]).sort();
    for (let k = 0; k < indices.length; k++) {
      res[indices[k]] = chars[k];
    }
  }

  return res.join("");
};