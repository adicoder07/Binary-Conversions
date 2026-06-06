print("--- Decimal to Binary Converter ---")

while True:
    user_input = input("\nEnter a decimal number to convert (or type 'exit' to quit): ")
    
    if user_input.lower() == 'exit':
        print("Exiting the program. Good luck with your project, Rohit!")
        break
        
    if not user_input.isdigit():
        print("Please enter a valid positive integer.")
        continue
        
    decimal_num = int(user_input)
    
    if decimal_num == 0:
        print("Binary Equivalent: 0")
        continue

    binary_digits = ""
    temp_num = decimal_num
    
    while temp_num > 0:
        remainder = temp_num % 2
        binary_digits = str(remainder) + binary_digits
        temp_num = temp_num // 2