import os

"""
A simple command-line chatbot for scheduling influenza vaccination appointments.
"""
def main():
    # create a new folder called /data, with a file /appointments.txt
    # also a file called slots.txt with 3 available slots
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists("data/appointments.txt"):
        with open("data/appointments.txt", "w") as f:
            f.write("")
    if not os.path.exists("data/slots.txt"):
        with open("data/slots.txt", "w") as f:
            f.write("1. June 10, 2024 - 10:00 AM\n")
            f.write("2. June 10, 2024 - 2:00 PM\n")
            f.write("3. June 11, 2024 - 11:00 AM\n")
    print("Hello, welcome to the HealthCare Scheduler. Are you looking to schedule an influenza vaccination?")
    
    # load existing data from appointments.txt and slots.txt if any
    with open("data/appointments.txt", "r") as f:
        appointments = []
        for line in f:
            line = line.strip()
            if line:
                parts = line.split(", ", 2)  # split into [name, age, slot_desc]
                if len(parts) == 3:
                    appointments.append(parts)
    with open("data/slots.txt", "r") as f:
        slots = [line.strip() for line in f if line.strip()]
        
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        elif user_input.lower() in ["yes", "y"]:
            name = input("Please enter your name: ")
            while True:
                age_input = input("Please enter your age: ")
                try:
                    age = int(age_input)
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid integer for age.")
            if age < 18:
                print("Sorry, you must be at least 18 years old to schedule an influenza vaccination.")
                continue
            print("Available appointment slots:")
            # Read slots from slots.txt
            with open("data/slots.txt", "r") as f:
                slots = [line.strip() for line in f if line.strip()]

            # Read booked slots from appointments.txt
            booked_slots = set()
            for line in appointments:
                if len(line) >= 3:
                    booked_slots.add(line[2])

            def get_slot_description(slot):
                parts = slot.split('. ', 1)
                return parts[1] if len(parts) == 2 else slot
            
            available_slots = [slot for slot in slots if get_slot_description(slot) not in booked_slots]

            for slot in available_slots:
                print(slot)
            slot_choice = input("Please select a slot by entering the corresponding number: ")
            chosen_slot = None
            for slot in available_slots:
                if slot.split('. ', 1)[0] == slot_choice:
                    chosen_slot = slot
                    break
            # have a confirmation before booking
            if chosen_slot:
                slot_desc = get_slot_description(chosen_slot)
                confirm = input(f"Please confirm your appointment for {slot_desc} (yes/no): ")
                if confirm.lower() in ["yes", "y"]:
                    with open("data/appointments.txt", "a") as f:
                        f.write(f"{name}, {age}, {slot_desc}\n")
                    print(f"Thank you {name}, your appointment has been scheduled for {slot_desc}.")
                else:
                    print("Appointment not booked.")
            else:
                print("Invalid choice or slot already booked. Please try again.")
        else:
            print("Sorry, I didn't understand that. Please type 'yes' to schedule an appointment or 'exit' to quit.")

if __name__ == "__main__":
    main()
