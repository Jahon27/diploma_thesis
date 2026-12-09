class Person:
    def __init__(self, name, phoneNumber, emailAddress):
        self.name = name
        self.phoneNumber = phoneNumber
        self.emailAddress = emailAddress

    def purchaseParkingPass(self):
        pass

class Student(Person):
    def __init__(self, name, phoneNumber, emailAddress, studentNumber, averageMark):
        super().__init__(name, phoneNumber, emailAddress)
        self.studentNumber = studentNumber
        self.averageMark = averageMark

    def isEligibleToEnroll(self):
        pass

    def getSeminarsTaken(self):
        pass

class Professor(Person):
    def __init__(self, name, phoneNumber, emailAddress, salary, staffNumber, yearsOfService, numberOfClasses):
        super().__init__(name, phoneNumber, emailAddress)
        self.salary = salary
        self.staffNumber = staffNumber
        self.yearsOfService = yearsOfService
        self.numberOfClasses = numberOfClasses

class Address:
    def __init__(self, street, city, state, postalCode, country):
        self.street = street
        self.city = city
        self.state = state
        self.postalCode = postalCode
        self.country = country

    def validate(self):
        pass

    def outputAsLabel(self):
        pass

def run_sequence():
    student = Student("John Doe", "123-456-7890", "john@example.com", "S123456", 85.5)
    address = Address("123 Main St", "Anytown", "CA", "12345", "USA")
    
    addressValid = address.validate()
    if addressValid:
        label = address.outputAsLabel()
        repeatEnrollmentCheck = True
        while repeatEnrollmentCheck:
            seminars = student.getSeminarsTaken()
            eligible = student.isEligibleToEnroll()
            repeatEnrollmentCheck = False
        confirmation = student.purchaseParkingPass()
    
    return addressValid, label, eligible, confirmation
