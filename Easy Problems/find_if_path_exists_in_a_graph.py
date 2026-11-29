class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        
    
       # let's say find(2), then 
        def find(x) -> int:
            if self.parent[x] == x:
                return x
            # optimization 
            self.parent[x] = find(self.parent[x]) # update the parent of visited node to direclty point it to parent?
            return find(self.parent[x]) # basically it will continue to recursively earch for the parent node
        
        def union(x, y):
            rootX = find(x) # find the parent node of x
            rootY = find(y)
            if rootX != rootY:
                self.parent[rootY] = rootX #basically rootX becomes the parent/root node of rootY

        
        self.parent = list(range(n)) # initialize a list with length n
        for i in range(n):
            self.parent[i] = i

        for edge in edges:
            a,b = edge
            union(a,b)

        
        if find(source) == find(destination):
            return True
        return False
        
        
        
     

        

        
