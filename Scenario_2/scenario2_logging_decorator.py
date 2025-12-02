import time
from functools import wraps

def log_execution_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Time: {end - start:.6f}s")
        return result
    return wrapper

@log_execution_time
def calculate_sum(n):
    return sum(range(1, n+1))

if __name__ == "__main__":
    print("Output:", calculate_sum(1000000))
