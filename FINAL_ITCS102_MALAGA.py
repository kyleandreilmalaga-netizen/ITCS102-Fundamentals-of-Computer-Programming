
def pause():
    input("\nPress ENTER to return to the submenu...")
def print_statements():
    while True:
        print("\n========== PRINT STATEMENTS ===========")
        print("[1] Display simple text")
        print("[2] Display lines")
        print("[3] Display numbers")
        print("[4] Display Text and Numbers")
        print("[5] Use specail characters")
        print("[6] Use the end parameter")
        print("[7] Return to the Menu")
        print("[8] Exit program")

        choice = input("Enter your choice: --> ")

        if choice == "1":
            print("\n--- DISPLAY A SIMPLE TEXT ---")
            print("Hello World!")
            print("Explanation: print() display text or information on the screen")
            pause()
        elif choice == "2":
            print("\n--- DISPLAY MULTIPLE LINES ---")
            print("Welcome to Python!")
            print("This is a Print Statements.")
            print("Enjoy Learning!")
            print("Explanation: Each print() statement normally displays its output on a new line.")
            pause()
        elif choice == "3":
            print("\n--- DISPLAY NUMBERS ---")
            print(100)
            print(200)
            print(500)
            print("Explanation: print() can display numbers as well as text.")
            pause()
        elif choice == "4":
            print("\n--- DISPLAY TEXT AND NUMBERS")
            print("My age is", 19)
            print("My birthday is December", 14)
            print("Explanation: Commas allow print() to display text and numbers together.")
            pause()
        elif choice == "5":
            print("\n--- USE SPECAIL CHARACTERS ---")
            print("Hello\nWorld!")
            print("Name:\tKyle")
            print("Explanation: \\n moves text to a new line, while \\t adds a tab space.")
            pause()
        elif choice == "6":
            print("\n--- USE THE END PARAMETER ---")
            print("Hello", end=" ")
            print("World!")
            print("Explanation: The end parameter changes what print() places at the end. Here, a space is used instead of new line.")
            pause()
        elif choice == "7":
            return "main"
        elif choice == "8":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 8.")
        
def variables():
    while True:
        print("\n========== VARIABES ==========")
        print("[1] String Variables")
        print("[2] Integer Variables")
        print("[3] Float Variables")
        print("[4] Multiple Variables")
        print("[5] Changing Variables values")
        print("[6] User input Variables")
        print("[7] Variables in caculations")
        print("[8] Return to the Menu")
        print("[9] Exit to program")

        choice = input("Enter your choice: --> ")

        if choice == "1":
            print("\n--- STRING VARIABLES ---")
            name = "Kyle"
            print("My name is", name)
            print("Explanation: A string varaibles stores text. Text is written inside quotation marks.")
            pause()

        elif choice == "2":
            print("\n--- INTEGER VARIABLES ---")
            age = 19
            year = 2026
            print("My age is ", age)
            print("Year ", year)
            print("Explanation: An integer (int) variables stores whole numbers.")
            pause()

        elif choice == "3":
            print("\n--- FLOAT VARIABLES ---")
            height = 170.5
            weight = 54.8
            print("My height is ", height, "cm")
            print("My weight is ", weight, "kg")
            print("Explanation: A float variables stores numbers with decimal places.")
            pause()

        elif choice == "4":
            print("\n--- MULTIPLE VARIABLES ---")
            name = "Kyle"
            age = 19
            course = "BSIT"
            print("My name is ", name)
            print("My age is ", age)
            print("My course is ", course)
            print("Explanation: A program can use multiple variables to store different pieces of information.")
            pause()

        elif choice == "5":
            print("\n--- CHANGING VARIABLES VALUE ---")
            score = 50
            print("Original Score ", score)
            score = 95
            print("Update Score ", score)
            print("Explanation: Assigning a new value changes the value stored in a variables.")
            pause()
        
        elif choice == "6":
            print("\n--- USER INPUT VARIABLES ---")
            name = input("Enter your name here --> ")
            age = input("Enter your age here --> ")
            print("Your name is ", name)
            print("Your age ", age)
            print("Explanation: Inout() accepts information from user, and the variables store that information.")
            pause()

        elif choice == "7":
            print("\n--- VARIABLES IN CACULATIONS ---")
            num1 = 20
            num2 = 10
            total = num1 + num2
            print("First number ", num1)
            print("Second number", num2)
            print("Total: ", total)
            print("Explanation: Variables can be used in caculations and their results can be stored in another variable.")
            pause()

        elif choice == "8":
            return "main"
        elif choice == "9":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 9.")
        
def operators():
    while True:
        print("\n============ OPERATORS ===========")
        print("[1] Arithmetic Operators")
        print("[2] Modulus Operators")
        print("[3] Exponentiation Operators")
        print("[4] Comparison Operators")
        print("[5] Logical Operators")
        print("[6] Assignment Operators")
        print("[7] Floor division")
        print("[8] Returnto the Menu")
        print("[9] Exit Program")

        choice = input("Enter your choice: --> ")

        if choice == "1":
            print("\n--- ARITHMETIC OPERATORS ---")
            num1 = 20
            num2 = 10
            print("Addition: ", num1 + num2)
            print("Subtraction: ", num1 - num2)
            print("Multiplication: ", num1 * num2)
            print("Division: ", num1 / num2)
            print("Explanation: Arithmetic operators perform basic mathematical operations: +,*,-, and / ")
            pause()

        elif choice == "2":
            print("\n--- MODULUS OPERATOR ---")
            print("Remainder:", 10 % 3)
            print("Explanation: The modulus operator (%) gives the remainder after divison.")
            pause()

        elif choice == "3":
            print("\n--- EXPONENTIATION OPERATOR ---")
            print("Result: ", 2 ** 3)
            print("Explanation: The exponentiation operator (**) raises a number to a power. 2 ** 3 means 2 x 2 x 2.")
            pause()

        elif choice == "4":
            print("\n--- COMPARISON OPERATORS ---")
            num1 = 10
            num2 = 5
            print("Equal:", num1 == num2)
            print("Not Equal:", num1 != num2)
            print("Greater than:", num1 > num2)
            print("Less than:", num1 < num2)
            print("Explantion: Comparison operators compare values and return eihter True or Flase.")
            pause()

        elif choice == "5":
            print("\n--- LOGICAL OPERATORS ---")
            age = 19
            has_id = True
            print("AND", age >= 18 and has_id)
            print("OR", age >= 18 or has_id)
            print("NOT", not has_id)
            print("Explantion: and requires both conditions to be True, or requires at least on True condition, and not reverse a Boolean value.")
            pause()

        elif choice == "6":
            print("\n--- ASSIGNMENT OPERATORS ---")
            number = 10
            print("Original Value:", number)
            number -= 3
            print("After -= 3:", number)
            number += 5
            print("After += 5:", number)
            number *= 2
            print("After *= 2", number)
            number /= 2
            print("After /= 2", number)
            print("Explantion: Assigment operators assign or update a variables value. For Example< += adds to the current value.")
            pause()

        elif choice == "7":
            print("\n--- FLOOR DIVISON ---")
            print("Floor Divison:", 17 // 5)
            print("Explanation: The Floor Divison operator (//) divides and rounds the result down to the nearest whole number.")
            pause()

        elif choice == "8":
            return "main"
        elif choice == "9":
            return "exit"
        else:
            print("Inavalid choice. Please select from number 1 - 9.")

def conditionals():
    while True:
        print("\n========= CONDITIONALS ==========")
        print("[1] Simple if statement")
        print("[2] if else statement")
        print("[3] if elif else statement")
        print("[4] Nested if statement")
        print("[5] Even or odd checker")
        print("[6] Positive, Negative or Zero")
        print("[7] Age eligibilty checker")
        print("[8] Return to the Menu")
        print("[9] Exit program")

        choice = input("Enter your choice: -->")

        if choice == "1":
            print("\n--- SIMPLE IF STATEMENT ---")
            age = 19
            if age >= 18:
                print("You are eligible.")
            print("Explanation: An if statement runs its indented code only when its conditon is True.")
        elif choice == "2":
            print("\n--- IF-ELSE STATEMENT ---")
            age = int(input("Enter your age --> "))
            if age >= 18:
                print("You are an adult.")
            else:
                print("You are a minor.")
            print("Explanation: if-else provides two possible paths. Python runs the if block or the else block.")
            pause()

        elif choice == "3":
            print("\n--- IF-ELIF-ELSE STATEMENT ---")   
            score = int(input("Enter your score --> "))
            if age >= 90:
                print("Grade: Excellent.")
            elif age >= 80:
                print("Grade: Very Good.")
            elif score >= 75:
                print("Grade: Passed")
            else:
                print("Grade: You Faild.")
            print("Explanation: elif ets python check additional conditions when the earlier condition is False.")
            pause()

        elif choice == "4":
            print("\n--- NESTED IF STATEMENT ---")
            age = int(input("Enter your age --> "))
            has_id = input("Do yo have an ID? (yes or no): ")  == "yes"
            if age >= 18:
                if has_id == "yes":
                    print("You are allowed to enter.")
                else:
                    print("You need an id")
            else:
                print("You are not old enough.")
            print("Explanation: A nested if is an if statement placed inside another if statement.")
            pause()

        elif choice == "5":
            print("\n--- EVEN OR ODD CHECKER ---")
            number = int(input("Enter a number: --> "))
            if number % 2 == 0:
                print("The number is EVEN number.")
            else:
                print("The number is ODD number.")
            print("Explanation: If a number divided by 2 ahs a remainder of 0, it is even; otherwise, it is odd.")
            pause()
        
        elif choice == "6":
            print("\n--- POSITIVE, NEGATIVE OR ZERO ---")
            number = float(input("Enter a number: --> "))
            if number > 0:
                print("The number is POSITIVE.")
            elif number < 0:
                print("The number is NEGATIVE")
            else:
                print("The number is ZERO.")
            print("Explanation: If, Elif, and Else check whether a number is above. below or equal to ZERO.")
            pause()
        elif choice == "7":
            print("\n--- AGE ELIGIBILITY CHECKER ---")
            age = int(input("Enter your age here: -->"))
            if age >= 18:
                print("You are a teenager.")
            elif age >= 23:
                print("You are an adult")
            else:
                print("You are a minor.")
            print("Explanation: The condition age check whether your age is a teenager, adult and minor.")
            pause()

        elif choice == "8":
            return "main"
        elif choice == "9":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 9")
        
def loops():
    while True:
        print("\n========= LOOPS ==========")
        print("[1] Basic for loop")
        print("[2] Basic while loop")
        print("[3] Using range")
        print("[4] Counting Numbers")
        print("[5] Count Down")
        print("[6] Nested for loop")
        print("[7] Multiplication table")
        print("[8] Return to the Menu")
        print("[9] Exit program")

        choice = input("Enter your choice: --> ")

        if choice == "1":
            print("\n--- BASIC FOR LOOP ---")
            for i in range(3):
                print("Hello World")
            print("Explanation: A for loop repeats a block of code for each item in a sequence. This example repeats three times.")
            pause()
        
        elif choice == "2":
            print("\n--- BAIC WHILE LOOP ---")
            count = 1
            while count <= 5:
                print("Count:", count)
                count += 1
                print("Explanation: A while loop repeats while its condition is True. count += 1 increases the counter so the loop can finish.")
                pause()

        elif choice == "3":
            print("\n--- USING RANGE ---")
            for number in range(1, 11):
                print(number)
            print("Explanation: range(1, 11) produce numbers from 1 up to, but not including 11.")
            pause()

        elif choice == "4":
            print("\n--- COUNTING NUMBERS ---")
            for number in range(1, 11):
                print(number)
            print("Explanation: The for loop display the numbers from 1 - 10.")
            pause()

        elif choice == "5":
            print("\n--- COUNT DOWN ---")
            for number in range(5, 0 , -1):
                print(number)
            print("START!")
            print("Explanation: range(5, 0, 1) counts backward because its step is -1.")
            pause()
        elif choice == "6":
            print("\n--- NRSTED FOR LOOP ---")
            for row in range(3):
                for column in range(3):
                    print("*", end = " ")
                print()
            print("Explanation: A nested loop is a loop inside another loop. The inner loop runs for each round of the other loop.")
            pause()

        elif choice == "7":
            print("\n--- MULTIPLICATION TABLE ---")
            number = int(input("Enter a number: "))

            for i in range(1, 11):
                print(number, "x", i, "=", number * i)
            print("Explantion: The loop repeats the multiplication caculation for numbers 1 through 10.")

        elif choice == "8":
            return "main"
        elif choice == "9":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 9")



def functions():
    while True: 
        print("\n========= FUNCTIONS ==========")
        print("[1] Defining a Function")
        print("[2] Calling a Function")
        print("[3] Function with a Parameter")
        print("[4] Function with Multiple Parameter")
        print("[5] Function with Return")
        print("[6] Function with Input")
        print("[7] Simple Calculator")
        print("[8] Return to the Menu")
        print("[9] Exit program")

        choice = input("Enter your choice here: --> ")

        if choice == "1":
            print("\n--- DEFINING A FUNCTION ---")
            def greet():
                print("Hello World!")
            greet()
            print("Explanation: The def keyword defines or creates a function.")
            pause()
        elif choice == "2":
            print("\n--- CALLING A FUNCTION ---")
            def welcome():
                print("Welcome to my menu")
            welcome()
            welcome()
            print("Explanation: A function runs when it is called by writing its name followed by paraentheses.")
            pause()
        elif choice == "3":
            print("\n--- FUNCTION WITH A PARAMETER ---")
            def greet(name):
                print("Hello", name)
            greet("Juan")
            print("Explanation: A parameter is information a function receives. In this examples, name is the parameter.")
            pause()
        elif choice == "4":
            print("\n--- FUNCTION WITH MULTIPLE PARAMETER ---")         
            def greet(name, age):
                print("Name", name)
                greet("Age", age)
                print("Explanation: A function can receive more than one parameter.")
                pause()
        elif choice == "5":
            print("\n--- FUNCTION WITH RETURN ---")
            def addition(num1, num2):
                return num1 + num2 
            result = addition(10, 20)
            print("Result:", result)
            print("Explantion: Return send a result back to the place where the function was called.")
            pause()
        elif choice == "6":
            print("\n--- FUNCTION WITH INPUT ---")
            def introduce():
                name = input("Enter your name here: --> ")
                print("Hello", name)
                print("Welcome to Python.")
            introduce()
            print("Explanation: A function can contain input() to recieve information from the user.")
            pause()
        elif choice == "7":
            print("\n--- SIMPLE CALCULATOR ---")
            def calculator(num1, num2):
                print("Addition", num1 + num2)
                print("Subtraction", num1 - num2)
                  
                print("Multiplication", num1 * num2)
                if num2 != 0:
                    print("Division", num1 / num2)
                else:
                    print("Division: Cannot divide by Zero.")
                    number1 = float(input("Enter a first number: --> "))
                    number2 = float(input("Enter a second number: --> "))
                calculator(number1, number2)
            
                print("Explanation: A function groups related calculations sp they can be reused.")
                pause()
        elif choice == "8":
            return "main"
        elif choice == "9":
             return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 9")
                        
def lits():
    while True:
        print("\n========= LITS ==========")
        print("[1] Creating List")
        print("[2] Accessing List Elements")
        print("[3] Changing List Elements")
        print("[4] Adding items to a List")
        print("[5] Removing items to a List")
        print("[6] Finding List Lenght]")
        print("[7] Looping through a List")
        print("[8] Return to the Menu")
        print("[9] Exit program")

        choice = input("Enter your choice here: --> ")

        if choice == "1":
            print("\n--- CREATING LIST ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("Fruits:", fruits)
            print("Explanation: A " \
            "list stores multiple items in one varibles. List use square brackets [].")
            pause()
        elif choice == "2":
            print("\n--- ACCESING LIST ELEMENTS ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("First Fruit: ", fruits[0])
            print("Second Fruit: ", fruits[1])
            print("Third Fruit: ", fruits[3])
            print("Explanation: List positions are called indexes. Indexing starts at 0, so fruits[0] is the first item.")
            pause()
        elif choice == "3":
            print("\n--- CHANGING LIST ELEMENTS ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("Original list: ", fruits)
            fruits[1] = "Grapes"
            print("Upated list: ", fruits)
            print("Explanation: You can replace a list item by assigning a new value to its index.")
            pause()
        elif choice == "4":
            print("\n--- ADDING ITEMS FROM A LIST ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("Original Fruit: ", fruits)
            fruits.append("Orange")
            print("After append()", fruits)
            fruits.insert(1, "Guava")
            print("After insert()", fruits)
            print("Explanation: .append() adds an item at the end. .insert() adds an item at a chosen index.")
            pause()
        elif choice == "5":
            print("\n--- REMOVING ITEMS FROM A LIST ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("Original Fruit: ", fruits)
            fruits.remove("Banana")
            print("After Remove ", fruits)
            fruits.pop()
            print("After Pop ", fruits)
            print("Explanation: remove() deletes a matching value. pop() removes the last item by default.")
            pause()
        elif choice == "6":
            print("\n--- FINFING LIST LENGHT ---")
            fruits = ["Apples", "Banana", "Mango"]
            print("Fruits: ", fruits)
            print("Number of fruits:", len(fruits))
            print("Explanation: len() returns the number of itmes in a list.")
            pause()
        elif choice == "7":
            print("\n--- LOOPING THROUGH LIST ---")
            fruits = ["Apples", "Banana", "Mango"]
            for fruits in fruits:
                print(fruits)
            print("Explanation: A list for loop can visit and display each item in a list.")
            pause()
        elif choice == "8":
            return "main"
        elif choice == "9":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 9")

def user_defined_programs():    
    while True:
        print("\n========= USER DEFINED PROGRAMS ==========")
        print("[1] Run a sample user defined  program")
        print("[2] View instruction")
        print("[3] Return to the Menu")
        print("[4] Exit program")

        choice = input("Enter your choice here: --> ")
        if choice == "1":
            print("\n--- SAMPLE USER DEFINED PROGRAM ---")
            print("This Example asks for two numbers and adds them.")
            first_number = float(input("Enter a first number: --> "))
            second_number = float(input("Enter a second number: -->"))
            total = first_number + second_number 
            print("The sum is: ", total)
            print("Explanation: A user-defined program is a program written to perform a task chosen by its creator. This example uses input, varibles, and addition.")
            pause()
        elif choice == "2":
            print("\n--- VIEW INSTRUCTION ---")
            print("1. choose a program from this submenu.")
            print("2. follow the prompts shown on the screen.")
            print("Explanation: Each sample program demonstrates how Python concepts can be combined to solve a simple task.")
            pause()
        elif choice == "3":
            return "main"
        elif choice == "4":
            return "exit"
        else:
            print("Invalid choice. Please select from number 1 - 4")

def main():
    while True:
        print("\n=======================================")
        print("      PYTHON FUNDAMENTALS      ")
        print("          MAIN MENU         ")

        print("======================================")

        print("[1] Print Statements")
        print("[2] Variables")
        print("[3] Operators")
        print("[4] Conditionals")
        print("[5] Loops")
        print("[6] Functions")
        print("[7] Lists")
        print("[8] User Defined Programs")
        print("[9] Exit program")

        choice = input("Enter your choice: --> ")

        if choice == "1":
            result = print_statements()
        elif choice == "2":
            result = variables()
        elif choice == "3":
            result = operators()
        elif choice == "4":
            result = conditionals()
        elif choice == "5":
            result = loops()
        elif choice == "6":
            result = functions()
        elif choice == "7":
            result = lits()
        elif choice == "8":
            result = user_defined_programs
        elif choice == "9":
            print("\n Thank you for using Python fundamentals!")
            break
        else:
            print("\n Invalid choice. Please select from number 1 - 9.")
            continue
        if result == "exit":
            print("\n Thank you for using Python fundamentals!")
            break
main()
    
