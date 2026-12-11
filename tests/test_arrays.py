from dsa.data_structures.arrays import DynamicArraySeq


def test_init_dynamic_array(): 
    array = DynamicArraySeq()
    assert array.A == [None, None]

def test_insert_last_dynamic_array():
    array = DynamicArraySeq()
    array.insert_last(0)
    array.insert_last(1)
    assert array.A == [0, 1, None, None]
    assert len(array) == 2

def test_build_dynamic_array():
    array = DynamicArraySeq() 
    array.build([0, 1])
    assert array.A == [0, 1, None, None]
    assert len(array) == 2

def test_insert_at_dynamic_array():
    array = DynamicArraySeq() 
    array.build([0, 1])
    array.insert_at(2, 2)
    assert array.A == [0, 1, 2, None]
    assert len(array) == 3