from field import Field

class Phone(Field):
    def __init__(self, number):
        if Phone.validate(number):
            super().__init__(number)
        else:
            raise ValueError("Incorrect number, must be 10 digits")

    @staticmethod    
    def validate(number: str) -> bool:
        return number.isdigit() and len(number) == 10   