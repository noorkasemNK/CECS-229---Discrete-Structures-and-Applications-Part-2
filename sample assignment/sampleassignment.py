""" -------------- PROBLEM 1 ------------- """

def hello(subject):
    """
    creates and returns a string with the greeting
    'Hello <insert subject>'
     @:param subject: str type; the subject to insert into the string
     @:returns: str type; the greeting message
     """

    return f"Hello, {subject}!"

""" -------------- PROBLEM 2 ------------- """


class Bug:
    """
    A class modeling a Bug object that can move on a coordinate plane
    """
    def __init__(self, name, position = None):
        # todo: implement the constructor
        pass
        self.name = name
        self.position = position if position is not None else [0,0]

    # todo: implement accessor and mutator methods
    def move_up(self, units):
        self.position[1] += units

    def move_down(self, units):
        self.position[1] -= units

    def move_left(self, units):
        self.position[0] -= units

    def move_right(self, units):
        self.position[0] += units

    def get_name(self):
        return self.name

    def get_position(self):
        return tuple(self.position)

    def set_name(self, name):
        self.name = name

    def set_position(self, x, y):
        self.position = [x, y]

    def __str__(self):
        return f"Name: {self.name}\nPosition: ({self.position[0]}, {self.position[1]})"


if __name__ == "__main__":
    print(hello("World"))

    bug1 = Bug("Ladybug")
    print(bug1)
    bug1.move_up(5)
    bug1.move_right(3)
    print(bug1)