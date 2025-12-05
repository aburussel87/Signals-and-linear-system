from functools import singledispatch

@singledispatch
def show(data):
    print("Default: ",data)

@show.register(int)
def _(data):
    print(f'integer: {data}')
@show.register(str)
def _(data):
    print(f'String: {data}')


show(10)
show("hi")
show([1,2,3,'russel'])

