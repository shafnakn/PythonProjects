import json
import os
import threading
import time
from datetime import datetime


# -----------------------------
# Contact Class
# -----------------------------
class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def display_contact(self):
        print(f"Name : {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }


# -----------------------------
# Message Class
# -----------------------------
class Message:
    def __init__(self, content, recipient, scheduled_time, status="Unsent"):
        self.content = content
        self.recipient = recipient
        self.scheduled_time = scheduled_time
        self.status = status

    def display_message(self):
        print("\n---------------------------")
        print("Recipient      :", self.recipient)
        print("Message        :", self.content)
        print("Scheduled Time :", self.scheduled_time)
        print("Status         :", self.status)
        print("---------------------------")

    def to_dict(self):
        return {
            "content": self.content,
            "recipient": self.recipient,
            "scheduled_time": self.scheduled_time,
            "status": self.status
        }


# -----------------------------
# Scheduler Class
# -----------------------------
class Scheduler:
    def __init__(self):
        self.messages = []
        self.contacts = []

        self.message_file = "messages.json"
        self.contact_file = "contacts.json"

        self.load_data()

        # Start background scheduler
        self.running = True
        threading.Thread(target=self.auto_send_messages, daemon=True).start()

    # -------------------------
    # Save Data
    # -------------------------
    def save_data(self):
        try:
            with open(self.message_file, "w") as file:
                json.dump(
                    [msg.to_dict() for msg in self.messages],
                    file,
                    indent=4
                )

            with open(self.contact_file, "w") as file:
                json.dump(
                    [con.to_dict() for con in self.contacts],
                    file,
                    indent=4
                )

        except Exception as e:
            print("Error saving data:", e)

    # -------------------------
    # Load Data
    # -------------------------
    def load_data(self):
        try:
            if os.path.exists(self.message_file):
                with open(self.message_file, "r") as file:
                    data = json.load(file)

                    for msg in data:
                        self.messages.append(
                            Message(
                                msg["content"],
                                msg["recipient"],
                                msg["scheduled_time"],
                                msg["status"]
                            )
                        )

            if os.path.exists(self.contact_file):
                with open(self.contact_file, "r") as file:
                    data = json.load(file)

                    for con in data:
                        self.contacts.append(
                            Contact(
                                con["name"],
                                con["phone"],
                                con["email"]
                            )
                        )

        except Exception as e:
            print("Error loading data:", e)

    # -------------------------
    # Add Contact
    # -------------------------
    def add_contact(self):
        try:
            name = input("Enter Contact Name: ")
            phone = input("Enter Phone Number: ")
            email = input("Enter Email: ")

            self.contacts.append(
                Contact(name, phone, email)
            )

            self.save_data()

            print("Contact added successfully!")

        except Exception as e:
            print("Error:", e)

    # -------------------------
    # Schedule Message
    # -------------------------
    def schedule_message(self):
        try:
            recipient = input("Recipient Name: ")
            content = input("Enter Message: ")

            date_time = input(
                "Enter Schedule Time (YYYY-MM-DD HH:MM): "
            )

            scheduled_time = datetime.strptime(
                date_time,
                "%Y-%m-%d %H:%M"
            )

            if scheduled_time <= datetime.now():
                raise ValueError(
                    "Scheduled time must be in the future!"
                )

            msg = Message(
                content,
                recipient,
                date_time
            )

            self.messages.append(msg)

            self.save_data()

            print("Message scheduled successfully!")

        except ValueError as e:
            print("Error:", e)

    # -------------------------
    # View Messages
    # -------------------------
    def view_messages(self):
        if not self.messages:
            print("No scheduled messages.")
            return

        for i, msg in enumerate(self.messages, start=1):
            print(f"\nMessage #{i}")
            msg.display_message()

    # -------------------------
    # Edit Message
    # -------------------------
    def edit_message(self):
        try:
            self.view_messages()

            index = int(
                input("Enter message number to edit: ")
            ) - 1

            if index < 0 or index >= len(self.messages):
                raise IndexError("Invalid message number!")

            msg = self.messages[index]

            msg.content = input(
                "Enter new message content: "
            )

            new_time = input(
                "Enter new time (YYYY-MM-DD HH:MM): "
            )

            dt = datetime.strptime(
                new_time,
                "%Y-%m-%d %H:%M"
            )

            if dt <= datetime.now():
                raise ValueError(
                    "Time must be in the future!"
                )

            msg.scheduled_time = new_time

            self.save_data()

            print("Message updated successfully!")

        except Exception as e:
            print("Error:", e)

    # -------------------------
    # Remove Message
    # -------------------------
    def remove_message(self):
        try:
            self.view_messages()

            index = int(
                input("Enter message number to remove: ")
            ) - 1

            if index < 0 or index >= len(self.messages):
                raise IndexError("Invalid message number!")

            self.messages.pop(index)

            self.save_data()

            print("Message removed successfully!")

        except Exception as e:
            print("Error:", e)

    # -------------------------
    # Notification System
    # -------------------------
    def auto_send_messages(self):
        while self.running:

            current_time = datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )

            for msg in self.messages:

                if (
                    msg.status == "Unsent"
                    and msg.scheduled_time <= current_time
                ):
                    msg.status = "Sent"

                    print("\n=================================")
                    print("NOTIFICATION")
                    print(
                        f"Message sent to {msg.recipient}"
                    )
                    print(f"Message: {msg.content}")
                    print("=================================\n")

                    self.save_data()

            time.sleep(30)


# -----------------------------
# Main Menu
# -----------------------------
def main():
    scheduler = Scheduler()

    while True:

        print("\n===== CHAT SCHEDULER =====")
        print("1. Add Contact")
        print("2. Schedule Message")
        print("3. View Messages")
        print("4. Edit Message")
        print("5. Remove Message")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                scheduler.add_contact()

            elif choice == "2":
                scheduler.schedule_message()

            elif choice == "3":
                scheduler.view_messages()

            elif choice == "4":
                scheduler.edit_message()

            elif choice == "5":
                scheduler.remove_message()

            elif choice == "6":
                scheduler.save_data()
                scheduler.running = False
                print("Exiting Scheduler...")
                break

            else:
                raise ValueError("Invalid menu option!")

        except Exception as e:
            print("Error:", e)


# Program Entry
if __name__ == "__main__":
    main()