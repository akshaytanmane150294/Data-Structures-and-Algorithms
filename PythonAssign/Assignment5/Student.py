class Student:
    def __init__(self, **kwargs):
        self.id = kwargs.get('id', 0)
        self.first_name = kwargs.get('first_name', '')
        self.last_name = kwargs.get('last_name', '')
        self.major = kwargs.get('major', '')
        self.credit_hours_completed = kwargs.get('credit_hours_completed', 0)
        self.gpa = kwargs.get('gpa', 0)

    def __str__(self):
        return self.first_name + " : " + self.last_name + " : " + str(self.id) + " : " + str(self.credit_hours_completed) + " : " + str(self.gpa)

    def __repr__(self):  # if we print a list containing students, repr is triggered
        return self.first_name + " : " + self.last_name + " : " + str(self.id) + " : " + str(self.credit_hours_completed) + " : " + str(self.gpa)