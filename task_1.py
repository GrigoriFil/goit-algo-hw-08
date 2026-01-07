import heapq

def minimize_cable_cost(cables):
    if len(cables) <= 1:
        return 0
    
    heapq.heapify(cables)
    
    total_cost = 0
    
    while len(cables) > 1:
        
        first_smallest = heapq.heappop(cables)
        second_smallest = heapq.heappop(cables)
        
        current_connection_cost = first_smallest + second_smallest

        total_cost += current_connection_cost

        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

cables = [4, 3, 2, 6]
print("Кабелі:", cables)
result = minimize_cable_cost(cables)
print("Мінімальні витрати:", result)