import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} ran in {time.time() - start} seconds")
        return result

    wrapper.__name__ = func.__name__
    return wrapper

def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"running {func.__name__}")
        result = func(*args, **kwargs)
        print(f"finished {func.__name__}")
        return result

    wrapper.__name__ = func.__name__
    return wrapper