def course_information(user_input, class_room_nbr, class_instructors, class_time):
    if user_input in class_room_nbr:
        room = class_room_nbr[user_input]
        instructor = class_instructors[user_input]
        time = class_time[user_input]
        print(f"Course information for {user_input}: Room: {room}, Instructor: {instructor}, Time: {time}")
        print()
    else:
        print("Please enter a valid course number")
        print()
              

if __name__ == '__main__':

    class_room_nbr = {
        "CSC101": 3004,
        "CSC102": 4501,
        "CSC103": 6755,
        "NET110": 1244,
        "COM241": 1411
    }

    class_instructors = {
        "CSC101": "Haynes",
        "CSC102": "Alvarado",
        "CSC103": "Rich",
        "NET110": "Burke",
        "COM241": "Lee"
    }

    class_time = {
        "CSC101": "8:00 a.m.",
        "CSC102": "9:00 a.m.",
        "CSC103": "10:00 a.m.",
        "NET110": "11:00 a.m.",
        "COM241": "1:00 p.m."
    }

    while True:
        user_input = input("Enter the course number (or 'q' to quit): ").strip()

        if user_input.lower() == 'q':
            print("Goodbye.")
            break

        course_information(user_input, class_room_nbr, class_instructors, class_time)
