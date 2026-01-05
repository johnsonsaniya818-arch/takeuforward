"""Given the integer day denoting the day number, print on the screen which day of the week it is. Week starts from Monday and for values greater than 7 or less than 1, print Invalid.

Ensure only the 1st letter of the answer is capitalised.

For printing use:-

for C++ : cout << variable_name;
for Java : System.out.print();
for Python : print()
for Javascript : console.log()"""

class Solution:
    
    def whichWeekDay(self, day):

        match day:

            case 1:

                print("monday")

            case 2:

                print("Tuesday")

            case 3:

                print("wendsday")

            case 4:

                print("Thursday")

            case 5:

                print("Friday")

            case 6:

                print("saturday")

            case 7:

                print("sunday")

            case _:

                print("invalid")

solution_instance=Solution()

solution_instance.whichWeekDay(3)

            

