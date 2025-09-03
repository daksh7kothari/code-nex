def get_marks(subject_name):
    while True:
        try:
            marks = int(input(f"Enter Marks of {subject_name} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")

def marks():
    sub1 = get_marks("Subject 1")
    sub2 = get_marks("Subject 2")
    sub3 = get_marks("Subject 3")
    sub4 = get_marks("Subject 4")
    sub5 = get_marks("Subject 5")
    total = sub1 + sub2 + sub3 + sub4 + sub5
    average = total / 5
    
    return sub1, sub2, sub3, sub4, sub5, total, average

def grade(average):
    if average >= 90:
        print("Grade: A")
    elif average >= 75:
        print("Grade: B")
    elif average >= 50:
        print("Grade: C")
    else:
        print("Grade: F")
def main():
    print("Welcome TO Grade Calculator Made By Daksh For CodeNex!!")
    s1, s2, s3, s4, s5, total, avg = marks()
    print("\n--- Marksheet ---")
    print(f"Subject 1: {s1}")
    print(f"Subject 2: {s2}")
    print(f"Subject 3: {s3}")
    print(f"Subject 4: {s4}")
    print(f"Subject 5: {s5}")
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")
    grade(avg)
main()