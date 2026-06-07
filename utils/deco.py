from flask import render_template
from functools import wraps

def http_get(func):
    func._method = ["GET"]
    return func

def http_post(func):
    func._method = ["POST"]
    return func

def http_get_post(func):
    func._method = ["GET", "POST"]
    return func

def route(path): # change path
    def decorator(func):
        func._path = path
        return func
    return decorator

def view(template):
    def decorator(func):
        @wraps(func)
        def wrap(*arg, **kwarg):
            result = func(*arg,**kwarg)
            if isinstance(result, dict):
                return render_template(template, **result)

            return result
        return wrap
    return decorator