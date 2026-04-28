class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

class Employee(Person):
    def __init__(self, name):
        super().__init__(name)
        self._details = {}
        self._bank_details = None

    @property
    def bank_details(self):
        return self._bank_details

    def set_details(self, department, position):
        self._details['department'] = department
        self._details['position'] = position

    def set_bank_details(self, acc_number):
        self._bank_details = {'acc_number': acc_number}
      
class Salary:
    def __init__(self, employee, ctc, gross_salary, tds, lop_days, bonus=0):
        self._employee = employee
        self._ctc = ctc
        self._gross_salary = gross_salary
        self._tds = tds
        self._lop_days = lop_days
        self._bonus = bonus
        
        self._calculate_salary_components()
        
    def _calculate_salary_components(self):
        self._lop_deduction = (self._gross_salary / 30) * self._lop_days
        self._adjusted_gross = self._gross_salary - self._lop_deduction
        
        self._basic_salary = 0.50 * self._ctc
        self._pf = 0.12 * self._basic_salary
        self._esi = 0.0075 * self._adjusted_gross
        
        self._actual_salary = self._adjusted_gross - self._pf - self._esi - self._tds + self._bonus

    @property
    def employee(self): return self._employee
    @property
    def gross_salary(self): return self._gross_salary
    @property
    def lop_deduction(self): return self._lop_deduction
    @property
    def bonus(self): return self._bonus
    @property
    def pf(self): return self._pf
    @property
    def esi(self): return self._esi
    @property
    def tds(self): return self._tds
    @property
    def actual_salary(self): return self._actual_salary
    
class Payroll:
    def __init__(self, month, year):
        self._month = month
        self._year = year
        self._salaries = []

    @property
    def month(self): return self._month
    @property
    def year(self): return self._year
    @property
    def salaries(self): return self._salaries

    def add_salary_record(self, salary_record):
        self._salaries.append(salary_record)

class AdminStaff:
    def __init__(self, role_name):
        self._role_name = role_name

    @property
    def role_name(self):
        return self._role_name

class FinanceOfficer(AdminStaff):
    def __init__(self):
        super().__init__("Finance Officer")

    def process_salary(self, employee, ctc, gross_salary, tds, lop_days, bonus):
        print(f"{self.role_name} processing salary for {employee.name}")
        return Salary(employee, ctc, gross_salary, tds, lop_days, bonus)

class HRManager(AdminStaff):
    def __init__(self):
        super().__init__("HR manager")
        self._payroll = None

    @property
    def payroll(self):
        return self._payroll

    def create_payroll(self, month, year):
        self._payroll = Payroll(month, year)
        print(f"{self.role_name}: Payroll {month} {year}")

    def manage_payment(self, finance_officer, employee, ctc, gross_salary, tds, lop_days=0, bonus=0, days_worked=None, total_working_days=30):
        if not employee.bank_details:
            print(f"{employee.name}. Flagging for report.")
            return

        for record in self._payroll.salaries:
            if record.employee.name == employee.name:
                print(f"{employee.name} in {self._payroll.month} {self._payroll.year}.")
                return

        if days_worked is not None:
            lop_days = total_working_days - days_worked
            print(f"Alternate Flow: {employee.name} worked for {days_worked} days out of {total_working_days}. Setting LOP days to {lop_days}.")

        salary_record = finance_officer.process_salary(employee, ctc, gross_salary, tds, lop_days, bonus)
        
        if salary_record.actual_salary < 0:
            print(f"Exception: Negative net salary ({salary_record.actual_salary:.2f}) for {employee.name}. Holding payroll.")
            return

        self._payroll.add_salary_record(salary_record)
        print(f" {employee.name}. Net Salary: {salary_record.actual_salary:.2f}")


if __name__ == "__main__":
    hr = HRManager()
    finance = FinanceOfficer()

    hr.create_payroll("April", 2026)
    
    

    
    
   

    emp2 = Employee("Raja")
    emp2.set_details("Marketing", "Senior")
    emp2.set_bank_details("1122334455")
    hr.manage_payment(finance, emp2, ctc=48000, gross_salary=30000, tds=3000, lop_days=3)

    emp_mid_month = Employee("Prabu")
    emp_mid_month.set_details("HR", "Recruiter")
    emp_mid_month.set_bank_details("5544332211")
    hr.manage_payment(finance, emp_mid_month, ctc=54000, gross_salary=45000, tds=2000, days_worked=15)

    emp_bonus = Employee("Ram")
    emp_bonus.set_details("Finance", "Analyst")
    emp_bonus.set_bank_details("6677889900")
    hr.manage_payment(finance, emp_bonus, ctc=72000, gross_salary=60000, tds=5000, bonus=10000)

    print("\n Final Payroll Report")
    print(f"Month: {hr.payroll.month}, Year: {hr.payroll.year}")
    for record in hr.payroll.salaries:
        total_deductions = record.pf + record.esi + record.tds + record.lop_deduction
        print(f"Employee: {record.employee.name} | Gross: {record.gross_salary} | LOP Deduction: {record.lop_deduction:.2f} | Bonus: {record.bonus} | Net Salary: {record.actual_salary:.2f}")
