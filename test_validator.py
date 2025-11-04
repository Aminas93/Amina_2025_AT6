from validator_class import UserInputValidator
validator = UserInputValidator ()
values =["3", "-1", "0", "abs", "10", "5"]
valid, invalid = validator.validate_positive_integers(values)
print("Valid numbers:", valid)
print("Invalid values:", invalid)
validator.display_message() 

print("\n-----------------------------\n")



validator2 = UserInputValidator()
values2 = ["1", "2", "x", "9", "-5", "12" ]
valid2, invalid2 = validator2.validate_positive_integers (values)
print("Validator 2 - Valid numbers:",  valid2)
print("Validator 2 - Valid values:", invalid2)
validator2.display_message()


