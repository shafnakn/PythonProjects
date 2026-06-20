import json
import os


# Employee Class
class Employee:
    def __init__(self, emp_id, name, position, department, salary, joining_date):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.department = department
        self.salary = salary
        self.joining_date = joining_date

    def display_details(self):
        print("\nEmployee Details")
        print("-" * 30)
        print(f"Employee ID  : {self.emp_id}")
        print(f"Name         : {self.name}")
        print(f"Position     : {self.position}")
        print(f"Department   : {self.department}")
        print(f"Salary       : {self.salary}")
        print(f"Joining Date : {self.joining_date}")

    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "position": self.position,
            "department": self.department,
            "salary": self.salary,
            "joining_date": self.joining_date
        }


# Employee Record System Class
class EmployeeRecordSystem:
    def __init__(self):
        self.file_name = "employees.json"
        self.employees = []
        self.load_data()

    # Load employee data from file
    def load_data(self):
        try:
            if os.path.exists(self.file_name):
                with open(self.file_name, "r") as file:
                    data = json.load(file)

                    for emp in data:
                        employee = Employee(
                            emp["emp_id"],
                            emp["name"],
                            emp["position"],
                            emp["department"],
                            emp["salary"],
                            emp["joining_date"]
                        )
                        self.employees.append(employee)

        except Exception as e:
            print("Error loading file:", e)

    # Save data to file
    def save_data(self):
        try:
            data = [emp.to_dict() for emp in self.employees]

            with open(self.file_name, "w") as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            print("Error saving file:", e)

    # Add employee
    def add_employee(self):
        try:
            emp_id = input("Enter Employee ID: ")

            for emp in self.employees:
                if emp.emp_id == emp_id:
                    raise ValueError("Employee ID already exists!")

            name = input("Enter Name: ")
            position = input("Enter Position: ")
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))
            joining_date = input("Enter Joining Date (DD-MM-YYYY): ")

            employee = Employee(
                emp_id,
                name,
                position,
                department,
                salary,
                joining_date
            )

            self.employees.append(employee)
            self.save_data()

            print("Employee added successfully!")

        except ValueError as e:
            print("Error:", e)

    # Update employee
    def update_employee(self):
        try:
            emp_id = input("Enter Employee ID to update: ")

            for emp in self.employees:
                if emp.emp_id == emp_id:
                    print("Leave blank to keep old value.")

                    name = input(f"Name ({emp.name}): ")
                    position = input(f"Position ({emp.position}): ")
                    department = input(f"Department ({emp.department}): ")
                    salary = input(f"Salary ({emp.salary}): ")
                    joining_date = input(f"Joining Date ({emp.joining_date}): ")

                    if name:
                        emp.name = name
                    if position:
                        emp.position = position
                    if department:
                        emp.department = department
                    if salary:
                        emp.salary = float(salary)
                    if joining_date:
                        emp.joining_date = joining_date

                    self.save_data()
                    print("Employee updated successfully!")
                    return

            raise Exception("Employee not found!")

        except Exception as e:
            print("Error:", e)

    # Remove employee
    def remove_employee(self):
        try:
            emp_id = input("Enter Employee ID to remove: ")

            for emp in self.employees:
                if emp.emp_id == emp_id:
                    self.employees.remove(emp)
                    self.save_data()

                    print("Employee removed successfully!")
                    return

            raise Exception("Employee not found!")

        except Exception as e:
            print("Error:", e)

    # Search employee
    def search_employee(self):
        try:
            keyword = input("Enter Employee ID or Name: ").lower()

            found = False

            for emp in self.employees:
                if (keyword == emp.emp_id.lower() or
                        keyword in emp.name.lower()):
                    emp.display_details()
                    found = True

            if not found:
                raise Exception("Employee not found!")

        except Exception as e:
            print("Error:", e)

    # Display all employees
    def display_all_employees(self):
        if not self.employees:
            print("No employee records available.")
            return

        print("\n===== Employee Records =====")

        for emp in self.employees:
            emp.display_details()


# Main Function
def main():
    system = EmployeeRecordSystem()

    while True:
        print("\n===== Employee Record System =====")
        print("1. Add Employee")
        print("2. Update Employee")
        print("3. Remove Employee")
        print("4. Search Employee")
        print("5. Display All Employees")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                system.add_employee()

            elif choice == "2":
                system.update_employee()

            elif choice == "3":
                system.remove_employee()

            elif choice == "4":
                system.search_employee()

            elif choice == "5":
                system.display_all_employees()

            elif choice == "6":
                print("Saving data and exiting...")
                system.save_data()
                break

            else:
                raise ValueError("Invalid menu choice!")

        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()