from dsa.data_structures.dynamic_array import DynamicArray


def test_create_dynamic_array(): 
    my_array = DynamicArray()
    assert my_array.array == [None]*2
    assert my_array.size == 0
    assert my_array.copies == 0

def test_grow_dynamic_array():
    my_array = DynamicArray()
    my_array.grow_array()
    assert my_array.array == [None]*4
    assert my_array.size == 0
    assert my_array.copies == 2

def test_set_end_dynamic_array():
    my_array = DynamicArray()
    my_array.set_end(0)
    my_array.set_end(1)
    assert my_array.array == [0, 1]
    assert my_array.size == 2
    assert my_array.copies == 0
    
    