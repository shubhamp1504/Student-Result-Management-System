import student

def calculate(mark_math, mark_science, marks_english, mark_hindi, mark_marathi):

    total=student.total_marks(mark_math, mark_science, marks_english, mark_hindi, mark_marathi)
    print(f"\nTotal marks is : {total}")

    persentage=student.persentage(total)
    print(f"persantage is : {persentage}")

    gread = student.gread(persentage)
    print(f"your gread is : {gread}")


def main():

    name=input("Enter student name :")

    print(f"\nWelcome {name} on Student Result Management System.\n")

    print("1 for add student result.")
    print("exit")

    choice=input("Enter your choice (1 or exit)")

    if choice == "1":
            
            roll_no = int(input("enter your roll no. :"))
            print("\nEnter your marks -")
            mark_math = int(input("Enter mathematics marks :"))
            mark_science = int(input("Enter science marks :"))
            marks_english = int(input("Enter english marks :"))
            mark_hindi = int(input("Enter hindi marks :"))
            mark_marathi = int(input("enter marathi marks :"))
            
            print("\nstudent details -")
            print(f"student name is :{name}")
            print(f"your roll no. :- {roll_no}")
            print(f"math marks    : {mark_math}")
            print(f"science marks : {mark_science}")
            print(f"english marks : {marks_english}")
            print(f"hindi marks   : {mark_hindi}")
            print(f"marathi marks : {mark_marathi}")

            calculate(mark_math, mark_science, marks_english, mark_hindi, mark_marathi)
            
    elif choice == "exit":
        print("program ended.")

    else:
         print("Invalied choice !")


if __name__ == "__main__":
     main()