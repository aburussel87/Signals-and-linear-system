class Student:
    def __init__(self, name, grade = 0):
        self.name = name
        self.__grade = grade

    @property
    def grade(self):
        return self.__grade
    @grade.setter
    def grade(self,newGrade):
        try:
            newGrade = int(newGrade)
        except (TypeError,ValueError) as e:
            raise type(e)('New Grade: ' + str(newGrade)+ ', is invalid!')
        if(newGrade<0) or (newGrade > 100):
            raise ValueError(f'New grade: {newGrade}, must be between 0 and 100')
        self.__grade = newGrade



def main():
    s1 = Student("Abu", 85)

   
    print(f"{s1.name}'s grade is: {s1.grade}")  # 85
    s1.grade = 92
    print(f"Updated grade: {s1.grade}") 

   
    try:
        s1.grade = "A+"
    except Exception as e:
        print(e)  

    try:
        s1.grade = 150
    except Exception as e:
        print(e)  

    try:
        print(s1.__grade)
    except Exception as e:
        print(e)  

    print("Access using _Student__grade:", s1._Student__grade)

if __name__ == "__main__":
    main()
