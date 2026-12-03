from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Step 1: give every ungrouped item its own new group
        group = group[:]
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: build item graph and group graph
        item_graph = defaultdict(list)
        item_indeg = [0] * n
        group_graph = defaultdict(list)
        group_indeg = [0] * m

        for i in range(n):
            for dep in beforeItems[i]:
                item_graph[dep].append(i)
                item_indeg[i] += 1
                if group[dep] != group[i]:
                    group_graph[group[dep]].append(group[i])
                    group_indeg[group[i]] += 1

        # Step 3: generic topological sort (Kahn's algorithm)
        def topo_sort(nodes, graph, indeg):
            q = deque(v for v in nodes if indeg[v] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        group_order = topo_sort(range(m), group_graph, group_indeg)
        item_order = topo_sort(range(n), item_graph, item_indeg)
        if not group_order or not item_order:
            return []

        # Step 4: bucket items by group, in item topological order
        items_in_group = defaultdict(list)
        for item in item_order:
            items_in_group[group[item]].append(item)

        # Step 5: concatenate according to group order
        res = []
        for g in group_order:
            res.extend(items_in_group[g])
        return res