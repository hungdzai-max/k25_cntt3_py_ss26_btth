from abc import ABC, abstractmethod

# ==============================================================================
# CLASS DEFINITIONS
# ==============================================================================

class Employee(ABC):
    """Lớp cha trừu tượng đại diện cho nhân viên nói chung."""
    
    def __init__(self, employee_id: str, name: str):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        """Hiển thị thông tin cơ bản của nhân viên."""
        class_name = self.__class__.__name__
        emp_type = "Full-time" if class_name == "FullTimeEmployee" else \
                   "Part-time" if class_name == "PartTimeEmployee" else "Intern"
                   
        print(f"Mã NV: {self.employee_id:<5} | Họ tên: {self.name:<15} | Loại: {emp_type}")

    @abstractmethod
    def calculate_salary(self) -> float:
        """Phương thức trừu tượng tính lương."""
        pass


class FullTimeEmployee(Employee):
    """Nhân viên toàn thời gian."""
    
    def __init__(self, employee_id: str, name: str, base_salary: float, bonus: float):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.bonus


class PartTimeEmployee(Employee):
    """Nhân viên bán thời gian."""
    
    def __init__(self, employee_id: str, name: str, working_hours: float, hourly_rate: float):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self) -> float:
        return self.working_hours * self.hourly_rate


class InternEmployee(Employee):
    """Thực tập sinh."""
    
    def __init__(self, employee_id: str, name: str, allowance: float):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self) -> float:
        return self.allowance


# ==============================================================================
# CHỨC NĂNG HỆ THỐNG
# ==============================================================================

def display_employees(employees_list):
    """Chức năng 1: Xem danh sách nhân viên."""
    print("\n--- DANH SÁCH NHÂN VIÊN ---")
    for employee in employees_list:
        employee.display_info()


def display_salaries(employees_list):
    """Chức năng 2: Tính lương toàn bộ nhân viên."""
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for employee in employees_list:
        salary = employee.calculate_salary()
        print(f"{employee.employee_id:<5} | {employee.name:<15} | Lương: {salary:,.0f} VND")


# ==============================================================================
# CHƯƠNG TRÌNH CHÍNH
# ==============================================================================

def main():
    # 4. Khởi tạo Mock Data
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]

    # 5. Menu chương trình
    while True:
        print("\n=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-3): ").strip()
        
        if choice == "1":
            display_employees(employees)
        elif choice == "2":
            display_salaries(employees)
        elif choice == "3":
            print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    main()
