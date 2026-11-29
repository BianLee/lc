class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))
    
        # initialize the array
        for i in range(n):
            parent[i] = i


        def find(x) -> int:
            if parent[x] == x: # base case
                return x
            parent[x] = find(parent[x]) # update so it directly points to root
            return find(parent[x])

        
        def union(x,y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                parent[rootY] = rootX
        
        for restriction in restrictions:
            a,b = restriction

        print("printing parent", parent)

        answer = []
            
        for a,b in requests:
            rootA = find(a)
            rootB = find(b)
            allowed = True # assume it's allowed until found otherwise (from checking restrictions)
 
            for x,y in restrictions:
                rootX = find(x) # get the parent of X 
                rootY = find(y) # get the parent of Y
                # check whether the groups conflict 

                #compare root of 2, root of 1 with root of 0, root of 1
                # basically need to ensure that roots don't match
                if ((rootA == rootX and rootB == rootY) or (rootA == rootY and rootB == rootX)):
                    allowed = False
                    break
            if allowed:
                union(a,b)
            answer.append(allowed)

        return answer
