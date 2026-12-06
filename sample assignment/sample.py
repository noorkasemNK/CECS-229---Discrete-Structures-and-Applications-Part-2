""" -------------- PROBLEM 1 ------------- """

def hello(subject):
    """
    creates and returns a string with the greeting
    'Hello <insert subject>'
     @:param subject: str type; the subject to insert into the string
     @:returns: str type; the greeting message
     """
    pass #todo: implement this method


""" -------------- PROBLEM 2 ------------- """


class Bug:
    """
    A class modeling a Bug object that can move on a coordinate plane
    """
    def __init__(self, name, position=[0, 0]):
        # todo: implement the constructor
        pass

    # todo: implement accessor and mutator methods

    def __str__(self):
        return f"Name: {self.name}\nPosition: ({self.position[0]}, {self.position[1]})"
