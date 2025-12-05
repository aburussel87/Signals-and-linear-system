def multi_dispatch(func):  #required for multi-parameter dispatch, python can only dispatch the first argument
    registry = {}

    def register(types):
        def inner(f):
            registry[types] = f
            return f
        return inner

    def wrapper(*args, **kwargs):
        types = tuple(type(a) for a in args)
        if types in registry:
            return registry[types](*args, **kwargs)
        else:
            return func(*args, **kwargs)
    wrapper.register = register
    return wrapper

# Default function
@multi_dispatch
def show(data1, data2):
    print("Default:", data1, data2)

# Register int, int
@show.register((int, int))
def _(data1, data2):
    print(f'Integer + Integer: {data1} {data2}')

# Register str, str
@show.register((str, str))
def _(data1, data2):
    print(f'String + String: {data1} {data2}')

# Register int, str
@show.register((int, str))
def _(data1, data2):
    print(f'Integer + String: {data1} {data2}')


show(10, 11)          
show("hi", "russel")  
show(1, "is my roll") 
show([1,2,3], "russel") 
