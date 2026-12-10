import numpy as np


class DynamicIntArray:
    def __init__(self,a):
        self.data = np.zeros(1)
        self.capacity = 1
        self.N = 0
    def _resize_(self):
        assert self.N == self.capacity
        tmp = np.zeros(self.capacity*2)
        for i in range(self.capacity):
            tmp[i] = self.data[i]
        self.capacity*=2
        self.data=tmp
    def insert(self,a):
        if self.N < self.capacity:
            self.data[self.N] = a
            self.N+=1
        else: 
            self._resize_()
            self.insert(a)
    def __iter__(self):
        for i in range(self.N):
            yield int(self.data[i])

    def _resize_down_(self):
        assert self.N == self.capacity//4
        tmp = np.zeros(self.capacity//2)
        for i in range(self.capacity//4):
            tmp[i] = self.data[i]
        self.capacity//=2
        self.data=tmp
    def delete(self,a):
        if self.N>self.capacity//4:
            for i in range(self.N):
                if self.data[i] == a:
                    self.data[i] = None
                    break 
            self.N-=1
        else:
            self._resize_down_()
            self.insert(a)

class bigraph:
    E = 0
    v = 0
    adjlisadj = None

    def __init__(self, path):
            f = open(path)
            self.V = int(f.readline())
            self.E = int(f.readline())
            self.adj = np.empty(self.V, dtype='object')
            for i in range(self.V):
                self.adj[i] = DynamicIntArray(0)
            for i in range(self.E):
                line = f.readline().strip()
                if not line:
                    break
                p,q = map(int, line.split())
                self.addEdge(p, q)
            f.close()
    def addEdge(self, p, q):
            self.adj[p].insert(q)
            self.adj[q].insert(p)
    def get_V(self):
            return self.V
    def get_E(self):
            return self.E
    def neighbor(self, p):
            return self.adj[p]
    def toString(self):
        for v in range(self.V):
            darr = self.neighbor(v)
            for w in darr:
                print(str(v) + " - " + str(w))



class depthfirstsearch:
    visited = None
    result = None
    g= None
    source  = None
    def __init__(self,graph , s):
        self.g = graph
        self.source = s
        self.visited = [False]*(graph.V+1)
        self.result = []

        self.dfs(s)
    def dfs(self , source):
        self.visited[source] = True
        self.result.append(source)
        for n in self.g.adj[source]:
            if self.visited[n] == False:
                self.dfs(n)

class breadthfirst_search:
    visited = None
    graph = None 
    result = None                                                                    

    def __init__(self , g ,s):
        self.graph = g
        self.visited = [False]*(g.V+1)
        self.result = []

        self.bfs(g,s)
        

    def bfs(self,graph, source):
        queue = []
        
        self.visited[source] = True
        queue.append(source)
        while len(queue)!= 0:
            v = queue.pop(0)
            self.result.append(v)

            for w in graph.adj[v]:

                if not self.visited[w]:
                    self.visited[w] = True
                    queue.append(w)            


class edge:
    _v_, _w_, _weight_ = None, None, None
    def __init__(self, v, w, weight):
        self._v_ = v
        self._w_ = w
        self._weight_ = weight
    def either(self): return self._v_
    def other(self, v):
        if self._v_ == v: return self._w_
        else: return self._v_
    def compareTo(self, that):
        if self._weight_ < that._weight_: return -1
        elif self._weight_ > that._weight_: return +1
        else: return 0
    def weight(self): return self._weight_
    def stringTo(self):
        print("vertex: ", self._v_, "to vextex", self._w_, "weight", self.weight())
        

class weight_graph:
    _v_=0
    _e_=0
    adjlist = None
    root = None
    def __init__(self, path, minpq):
        f = open(path)
        self._v_ = int(f.readline())
        self._e_ = int(f.readline())
        self.adjlist = np.empty(self._v_, dtype = object)
        for i in range(self._v_):
            self.adjlist[i] = []
        for i in range(self._e_):
            a, b, c = f.readline().split(' ')
            p, q = int(a), int(b)
            w = float(c)
            e = edge(p, q, w)
            self.add_edge(e)
        #self.size = S
        f.close()
    def get_V(self):
        return self.V
    def get_E(self):
        return self.E
    def adj(self, p):
        return self.root[p]
    def add_edge(self, e):
        p = e.either()
        q = e.other(p)
        w = e._weight_
        self.adjlist[p].append(e)
        

import heapq

class shortest_path_tree:


    def djikstraaa(g,source):
        distance = [float("inf") for _ in range(g.V)]
        distance[source] = 0

        priority_que = [[0, source]]

        while len(priority_que) !=0:
            c_d, node = heapq.heappop(priority_que)
            for adj_node,weight in g.adj_list[node]:
                distance_travel  = c_d + weight
                if distance_travel < distance[adj_node]:
                    distance[adj_node] = distance_travel
                    heapq.heappush(priority_que,[distance_travel, adj_node])

        return distance 


class minimum_spanning_tree:

    def primsminspanningtree(V:int , adj :list[list[int]]):
        mst= []
        Sum = 0
        visited =[False for _ in range(V)]
        priority_que = []
        priority_que.append([0,0,-1])
        while len(priority_que) != 0:
            wt,node,papa = heapq.heappop(priority_que)
            if visited[node] == False:
                visited[node] =True
                if papa != -1:
                    Sum += wt
                    mst.append([papa,node])
                    for adjNode,wtt in adj[node]:
                        if visited[adjNode] == 0:
                            heapq.heappush(priority_que,[wtt,adjNode,node])

        return mst,Sum

    def kruskal_without_union_find(V, edges):

        edges.sort(key=lambda x: x[2])

        mst = []

        def creates_cycle(u, v):

            visited = [False] * V

            def dfs(x):
                visited[x] = True

                if x == v:
                    return True

                for neighbor, weight in adj[x]:
                    if not visited[neighbor] and dfs(neighbor):
                        return True

                return False

            return dfs(u)

        adj = [[] for _ in range(V)]

        for u, v, w in edges:

            if not creates_cycle(u, v):

                mst.append((u, v, w))

                adj[u].append((v, w))
                adj[v].append((u, w))

            if len(mst) == V - 1:
                break

        return mst
        
        
class minHeap:
    def __init__(self, noOfEdges):
        self.data = np.empty(noOfEdges, dtype = object)
        self.N = 1
        self.size = noOfEdges
    def insert(self, edge):
        if self.N >= self.size:
            pass 
        self.data[self.N] = edge
        self.swim(self.N)
        self.N +=  1

    def get_min(self):
        if self.size == 0:
            return None
        min_elem = self.data[1]
        self.data[1] = self.data[self.N - 1]
        self.N -= 1
        self.sink(1)
        return min_elem

    def swim(self, index):
        parent_index = index // 2
        if index > 1 and self.data[index].compareTo(self.data[parent_index]) < 0:
            self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]
            self.swim(parent_index)

    def sink(self, index):
        smallest = index
        left_child = 2 * index
        right_child = 2 * index + 1

        if left_child < self.N and self.data[left_child].compareTo(self.data[smallest]) < 0:
            smallest = left_child
        elif right_child < self.size and self.data[right_child].compareTo(self.data[smallest]) < 0:
            smallest = right_child

        if smallest != index:
            self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
            self.sink(smallest)


class diGraph():
    root = None
    node =None
    edge = None
    def __init__(self, node_count):
        if node_count<0:
            raise ValueError('Number of nodes cannot be negative!')
        self.N = node_count
        self.E = 0

        self.adj_list = {i: DynamicIntArray() for i in range(self.N)}

        self.adj_matrix = ([0]*self.N for i in range(self.N))

    def _check_node(self , node):
        if not isinstance(node, int) or node < 0 or node >= self.V:
            raise ValueError("Invalid vertex number.")

    def add_edge(self, u,v):
        if self.adj_matrix[u][v] == 0:
            self.adj_list[u].append(v)
            self.adj_matrix[u][v] = 1
            self.E += 1

    def neighbors(self, node):
            self._check_node(node)
            return list(self.adj_list[node])

    def print_adjacency_matrix(self):
            print("Adjacency matrix:")
            for row in self.adj_matrix:
                print(*row)

    def readfrom_file(self, fpath):        
       
        #here i put the input as the first index of the file should have the node count and the second should have  edge count

        f = open(fpath)
        self.N = int(f.readline())
        self.E = int(f.readline())
        for i in range(self.V):
            self.root[i] = DynamicIntArray(0)
            for i in range(self.E):
                    line = f.readline().strip()
                    if not line:
                        break
                    u,v = map(int, line.split())
                    self.add_edge(u, v)
        f.close()
