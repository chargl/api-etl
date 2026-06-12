"""
basic util to yield part of a list to be able to work through it in chunks
"""

def chunks(lst, size):
    for i in range(0, len(lst), size):
        yield lst[i:i + size]