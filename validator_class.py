class UserInputValidator:
    def validate_positive_integers(self, values):
        valid_numbers = []
        invalid_values =[]

        for value in values:
            if value.isdigit() and int(value) > 0:
                valid_numbers.append(int(value))
            else: 
                invalid_values.append(value)
        return valid_numbers, invalid_values  
    def display_message(self):
        print("The class checks a list of strings for valid positi intergers")               