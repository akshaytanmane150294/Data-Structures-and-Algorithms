

# import cProfile

# def my_function():
#     for i in range(100):
#         pass
# line_profiler.run('my_function()')

from line_profiler import LineProfiler


def slow_function():
    total = 0
    for i in range(1000000):
        total += i
    return total


lp = LineProfiler()
lp.add_function(slow_function)

lp.run('slow_function()')
lp.print_stats()
