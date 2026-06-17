class solution(object):
    def mincostcandy(self,cost):
        cost.sort()
        mincost = 0
        if len(cost) % 3 != 0:
            y = len(cost) % 3
            for i in range(y):
                mincost += cost[0]
                cost.remove(cost[0])

        x = int(len(cost) / 3)
        for i in range(0, x, 1):
            mincost += cost[i]
        for i in range(x + 1, len(cost) + 1, 2):
            mincost += cost[i]
        return mincost

