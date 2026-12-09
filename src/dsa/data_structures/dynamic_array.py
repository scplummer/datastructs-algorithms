
class DynamicArray:
    def __init__(self):
        self.array = [None]*2
        self.size = 0 # counts occupied
        self.copies = 0
    def grow_array(self) -> None:
        new_array = [None]* 2 * len(self.array)
        new_array[0:len(self.array)] = self.array
        self.copies += len(self.array)
        self.array = new_array
        del new_array

    def set_end(self, value: int) -> None:
        if self.size >= len(self.array):
           self.grow_array() 
           self.array[self.size] = value
           self.size += 1
        else:
            self.array[self.size] = value
            self.size += 1

    def get_at(self, i: int) -> int:
        if i >= self.size or i < 0:
            raise IndexError

        return self.array[i]

if __name__ == "__main__":
    
    my_array = DynamicArray()
    for i in range(9): my_array.set_end(i) 
    print(my_array.get_at(8))
    print([my_array.array, len(my_array.array), my_array.size, my_array.copies])
        