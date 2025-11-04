from validator_class import UserInputValidator
validator = UserInputValidator ()
values =["3", "-1", "0", "abs", "10", "5"]
valid, invalid = validator.validate_positive_integers(values)
print("Valid numbers:", valid)
print("Invalid values:", invalid)
validator.display_message() 