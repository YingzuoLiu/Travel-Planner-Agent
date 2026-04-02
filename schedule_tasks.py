from collections import defaultdict, deque


def schedule_tasks(tasks):
    
    # downstream graph
    graph = defaultdict(list)
    
    # 每个 task 还有多少依赖没完成
    indegree = {}
    
    # 1) 初始化所有 task 入度
    for task in tasks:
        indegree[task] = 0
    
    # 2) 建图
    for task, deps in tasks.items():
        for dep in deps:
            graph[dep].append(task)
            indegree[task] += 1
    
    # 3) 找 ready tasks
    queue = deque()
    for task in indegree:
        if indegree[task] == 0:
            queue.append(task)
    
    order = []
    
    # 4) BFS 调度
    while queue:
        cur = queue.popleft()
        order.append(cur)
        
        for nxt in graph[cur]:
            indegree[nxt] -= 1
            
            if indegree[nxt] == 0:
                queue.append(nxt)
    
    # 5) cycle check
    if len(order) != len(tasks):
        return []
    
    return order
