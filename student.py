class Student:

    def __init__(self, roll_no, name, age, course):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"Roll_No.: {self.roll_no}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Course : {self.course}")


    def to_file(self):
        return f"{self.roll_no},{self.name},{self.age},{self.course}\n"
    
    @classmethod
    def from_file(cls, line):
        data =line.strip().split(",")
        return cls(int(data[0]),data[1],int(data[2]),data[3])
    