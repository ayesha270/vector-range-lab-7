class Vector:
    def __init__(self, d):
        self.__coordinates = [0] * d

    def __len__(self):
        return len(self.__coordinates)

    def __getitem__(self, j):
        return self.__coordinates[j]

    def __setitem__(self, j, val):
        self.__coordinates[j] = val

    def __add__(self, other):
        if len(self) != len(other):
            raise ValueError("Dimension must agree")
        result = self.__class__(len(self))
        for j in range(len(self)):
            result[j] = self[j] + other[j]
        return result

    def __sub__(self, other):
        if len(self) != len(other):
            raise ValueError("Dimension must agree")
        result = self.__class__(len(self))
        for j in range(len(self)):
            result[j] = self[j] - other[j]
        return result

    def dot(self, other):
        if len(self) != len(other):
            raise ValueError("Dimension must agree")
        return sum(self[j] * other[j] for j in range(len(self)))

    def cross(self, other):
        if len(self) != 3 or len(other) != 3:
            raise ValueError("Cross product is only defined for 3D vectors")
        result = self.__class__(3)
        result[0] = self[1] * other[2] - self[2] * other[1]
        result[1] = self[2] * other[0] - self[0] * other[2]
        result[2] = self[0] * other[1] - self[1] * other[0]
        return result

    def clone(self):
        result = self.__class__(len(self))
        for j in range(len(self)):
            result[j] = self[j]
        return result

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False
        return self.__coordinates == other.__coordinates

    def __ne__(self, other):
        return not self == other

    def __str__(self):
        return '<' + str(self.__coordinates)[1:-1] + '>'
