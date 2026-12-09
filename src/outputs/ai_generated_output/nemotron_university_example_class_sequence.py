class Person:
    def __init__(self, name: str, phoneNumber: str, emailAddress: str):
        self.name = name
        self.phoneNumber = phoneNumber
        self.emailAddress = emailAddress
        self.address = None  # optional Address (lives at 0..1)

    def purchaseParkingPass(self):
        # TODO: implement logic; return confirmation
        return None


class Student(Person):
    def __init__(self, name: str, phoneNumber: str, emailAddress: str,
                 studentNumber: int, averageMark: int):
        super().__init__(name, phoneNumber, emailAddress)
        self.studentNumber = studentNumber
        self.averageMark = averageMark
        self._seminars_taken = 0  # internal counter for getSeminarsTaken
        self._supervisors = []    # list of Professor objects supervising this student (1..5)

    def isEligibleToEnroll(self, course: str) -> bool:
        # Eligibility logic can use averageMark etc.; placeholder implementation
        return self.averageMark >= 50

    def getSeminarsTaken(self) -> int:
        return self._seminars_taken


class Professor(Person):
    def __init__(self, name: str, phoneNumber: str, emailAddress: str,
                 salary: int, staffNumber: int, yearsOfService: int,
                 numberOfClasses: int):
        super().__init__(name, phoneNumber, emailAddress)
        self._salary = salary          # protected
        self._staffNumber = staffNumber  # protected
        self.__yearsOfService = yearsOfService  # private
        self.numberOfClasses = numberOfClasses
        self._supervised_students = []   # list of Student objects supervised (0..*)

    # Example helper to manage supervision (not in diagram but needed to maintain the association)
    def add_supervised_student(self, student: Student):
        self._supervised_students.append(student)
        student._supervisors.append(self)


class Address:
    def __init__(self, street: str, city: str, state: str,
                 postalCode: int, country: str):
        self.street = street
        self.city = city
        self.state = state
        self.postalCode = postalCode
        self.country = country

    def validate(self) -> bool:
        # According to class diagram, returns bool.
        # NOTE: Sequence diagram suggests it returns str (inconsistency).
        # Simple validation placeholder.
        return bool(self.street and self.city)

    def outputAsLabel(self) -> str:
        # According to class diagram, returns str.
        # NOTE: Sequence diagram suggests it returns bool (inconsistency).
        return f"{self.street}, {self.city}, {self.state} {self.postalCode}, {self.country}"