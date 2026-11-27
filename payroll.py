print("PAYROLL MACHINE")
print("A normal week is 40 hours. Extra hours are paid 1.5 times.")

company_gross = 0.0
company_cut = 0.0
company_net = 0.0

print("WORKER 1")
name_1 = input("Name: ")
rate_1 = float(input("Pay per hour: "))
hours_1 = float(input("Hours worked: "))
cut_percent_1 = float(input("Deduction percent: "))

while rate_1 < 0 or hours_1 < 0 or cut_percent_1 < 0 or cut_percent_1 > 100:
    print("Sorry, those numbers are not allowed. Please type them again.")
    rate_1 = float(input("Pay per hour: "))
    hours_1 = float(input("Hours worked: "))
    cut_percent_1 = float(input("Deduction percent: "))

normal_hours_1 = min(hours_1, 40)
extra_hours_1 = max(hours_1 - 40, 0)
normal_pay_1 = round(normal_hours_1 * rate_1, 2)
extra_pay_1 = round(extra_hours_1 * (rate_1 * 1.5), 2)
gross_1 = round(normal_pay_1 + extra_pay_1, 2)
cut_1 = round(gross_1 * (cut_percent_1 / 100), 2)
net_1 = round(gross_1 - cut_1, 2)

company_gross += gross_1
company_cut += cut_1
company_net += net_1

print()
print(name_1, "normal hours:", normal_hours_1)
print(name_1, "overtime hours:", extra_hours_1)
print(name_1, "normal pay:", normal_pay_1)
print(name_1, "overtime pay:", extra_pay_1)
print(name_1, "gross pay:", gross_1)
print(name_1, "deduction:", cut_1)
print(name_1, "net pay:", net_1)

print("Less than 40 hours?", hours_1 < 40)
print("Exactly 40 hours?", hours_1 == 40)
print("More than 40 hours?", hours_1 > 40)
print("Gross pay more than 20000?", gross_1 > 20000)

if extra_hours_1 > 0 and gross_1 > 20000:
    print(name_1, "worked overtime AND earned more than 20000.")
if hours_1 > 60:
    print("Watch out!", name_1, "worked more than 60 hours.")

print("WORKER 2")
name_2 = input("Name: ")
rate_2 = float(input("Pay per hour: "))
hours_2 = float(input("Hours worked: "))
cut_percent_2 = float(input("Deduction percent: "))

while rate_2 < 0 or hours_2 < 0 or cut_percent_2 < 0 or cut_percent_2 > 100:
    print("Sorry, those numbers are not allowed. Please type them again.")
    rate_2 = float(input("Pay per hour: "))
    hours_2 = float(input("Hours worked: "))
    cut_percent_2 = float(input("Deduction percent: "))

normal_hours_2 = min(hours_2, 40)
extra_hours_2 = max(hours_2 - 40, 0)
normal_pay_2 = round(normal_hours_2 * rate_2, 2)
extra_pay_2 = round(extra_hours_2 * (rate_2 * 1.5), 2)
gross_2 = round(normal_pay_2 + extra_pay_2, 2)
cut_2 = round(gross_2 * (cut_percent_2 / 100), 2)
net_2 = round(gross_2 - cut_2, 2)

company_gross += gross_2
company_cut += cut_2
company_net += net_2

print(name_2, "normal hours:", normal_hours_2)
print(name_2, "overtime hours:", extra_hours_2)
print(name_2, "normal pay:", normal_pay_2)
print(name_2, "overtime pay:", extra_pay_2)
print(name_2, "gross pay:", gross_2)
print(name_2, "deduction:", cut_2)
print(name_2, "net pay:", net_2)

print("Less than 40 hours?", hours_2 < 40)
print("Exactly 40 hours?", hours_2 == 40)
print("More than 40 hours?", hours_2 > 40)
print("Gross pay more than 20000?", gross_2 > 20000)

if extra_hours_2 > 0 and gross_2 > 20000:
    print(name_2, "worked overtime AND earned more than 20000.")
if hours_2 > 60:
    print("what!", name_2, "worked more than 60 hours.")

print("WORKER 3")
name_3 = input("Name: ")
rate_3 = float(input("Pay per hour: "))
hours_3 = float(input("Hours worked: "))
cut_percent_3 = float(input("Deduction percent: "))

while rate_3 < 0 or hours_3 < 0 or cut_percent_3 < 0 or cut_percent_3 > 100:
    print("Sorry, those numbers are not allowed. Please type them again.")
    rate_3 = float(input("Pay per hour: "))
    hours_3 = float(input("Hours worked: "))
    cut_percent_3 = float(input("Deduction percent: "))

normal_hours_3 = min(hours_3, 40)
extra_hours_3 = max(hours_3 - 40, 0)
normal_pay_3 = round(normal_hours_3 * rate_3, 2)
extra_pay_3 = round(extra_hours_3 * (rate_3 * 1.5), 2)
gross_3 = round(normal_pay_3 + extra_pay_3, 2)
cut_3 = round(gross_3 * (cut_percent_3 / 100), 2)
net_3 = round(gross_3 - cut_3, 2)

company_gross += gross_3
company_cut += cut_3
company_net += net_3

print(name_3, "normal hours:", normal_hours_3)
print(name_3, "overtime hours:", extra_hours_3)
print(name_3, "normal pay:", normal_pay_3)
print(name_3, "overtime pay:", extra_pay_3)
print(name_3, "gross pay:", gross_3)
print(name_3, "deduction:", cut_3)
print(name_3, "net pay:", net_3)

print("Less than 40 hours?", hours_3 < 40)
print("Exactly 40 hours?", hours_3 == 40)
print("More than 40 hours?", hours_3 > 40)
print("Gross pay more than 20000?", gross_3 > 20000)

if extra_hours_3 > 0 and gross_3 > 20000:
    print(name_3, "worked overtime AND earned more than 20000.")
if hours_3 > 60:
    print("Watch out!", name_3, "worked more than 60 hours.")

print("PAYROLL REPORT")
print("Worker 1:", name_1, "gross", gross_1, "net", net_1)
print("Worker 2:", name_2, "gross", gross_2, "net", net_2)
print("Worker 3:", name_3, "gross", gross_3, "net", net_3)
print()
print("Company gross pay:", round(company_gross, 2))
print("Company deductions:", round(company_cut, 2))
print("Company net pay:", round(company_net, 2))
print("Payroll done.")