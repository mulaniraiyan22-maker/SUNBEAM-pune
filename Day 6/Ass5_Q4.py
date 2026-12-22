#4. Unique Student Attendance
#•Create two sets representing students attending classes on Monday and Tuesday.
#• Find students who attended both days.
#• Find students who attended only Monday.
#• Find students who attended only Tuesday.

def fun4():
    s1 = {"Raiyan", "Manthan", "Vishal", "Shreyash", "Shlok"}
    s2 = {"Suresh", "Kumar", "Raiyan", "Manthan", "Vishal"}

    print(f"Students Attending Class On Monday : {s1}")
    print(f"Students Attending Class On Tuesday: {s2}")

    # 1. Students who attended both days
    print(f"Students Who Attended Both Days (Monday and Tuesday): {s1.intersection(s2)}")

    # 2. Students who attended only Monday
    print(f"Students Who Attended Only Monday: {s1.difference(s2)}")

    # 3. Students who attended only Tuesday
    print(f"Students Who Attended Only Tuesday: {s2.difference(s1)}")

fun4()
