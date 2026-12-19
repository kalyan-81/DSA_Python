# Given the first 2 terms A1 and A2 of an Arithmetic Series. Find the Nth term of the series.
# INPUT:
# A1=2
# A2=4
# N=4
# 
# OUTPUT
# 5
# 
# EXPLANATION
# THE SERIES IS 2,4,6,8,10...
# Thus, 4th term is 5.

def seriesAP(A1,A2,N):
    # Calculate the common difference
    d = A2 - A1
    
    # Calculate the Nth term using the formula: An = A1 + (N-1)*d
    An = A1 + (N - 1) * d
    
    return An


# Example usage
A1 = 2  
A2 = 4
N = 4
result = seriesAP(A1, A2, N)
print(result)  # Output: 8