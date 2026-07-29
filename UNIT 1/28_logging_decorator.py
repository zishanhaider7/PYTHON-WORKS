"""
import logging

def log_function_call(func):
    def decorated(*args, **kwargs):
        logging.info(
            f"Calling {func.__name__} with args={args}, kwargs={kwargs}"
        )

        result = func(*args, **kwargs)

        logging.info(
            f"{func.__name__} returned {result}"
        )

        return result

    return decorated


@log_function_call
def my_function(a, b):
    return a + b

"""

import logging

logging.basicConfig(level=logging.INFO)

def function(func):
    def dec(*arg,**warg):
        logging.info(f"{func.__name__} is open and it take {arg}and {warg}")
        result=func(*arg,**warg)

        logging.info(f"{func.__name__} return {result}")
        return result
    return dec

@function
def add(a,b):
    return a+b

add(2,3)