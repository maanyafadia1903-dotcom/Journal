import logging
import time
import functools # so that decorator doesnt overwrite the function with a wrapper function
logger = logging.getLogger(__name__)

def log_call(func):
    """Logs the function name and arguments everytime it's called"""
    @functools.wraps(func)
    def wrapper(*args,**kwargs): # args thi tuple ma store thase and kwargs to mood tag aeva keywords
        args_strs = [repr(a) for a in args[1:]] # index 1 so the obj or the self part is omitted
        arg_strs= arg_strs+ [f"{k} = {v!r}" for k,v in kwargs.items()]
        logger.info(f"Called {func.__name__}({','.join(arg_strs)})")
        return func(*args, **kwargs)
    return wrapper

def timing(func):
    """Prints how long a function took to run"""
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter() 
        result = func(*args,**kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} completed in {elapsed:.4f} seconds")
        return result
    return wrapper

def retry(times = 3):
    """Retries a function upto N times if it raises an exception"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    logger.warning(f"Attempt {attempt}/{times} failed for {func.__name__}: {e}")
            raise last_exc
        return wrapper
    return decorator