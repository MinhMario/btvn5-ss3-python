choice='y'
while choice!="n":
    id=input('ID employee')
    full_name=input('Enter full name')
    salary=float(input('Salary'))
    while salary <=0:
     print('Lỗi :Lương không thể số âm hoặc bằng 0')
     salary=float(input('Salary'))
     
    performance_score=float(input('Enter performance_score'))
    while(performance_score<1 or performance_score>5):
            print("Lỗi:KPI phải nằm trong 1.0 và 5.0")
            performance_score=float(input('Enter performance_score'))
    year_of_experience=int(input('Enter year of exp'))
    while(year_of_experience<0):
     print("Số năm kinh nghiệm không hợp lệ")
     year_of_experience=int(input('Enter year of exp'))
     
    print('E-PROFILE CẬP NHẬT')
    print(f'--ID:{id}')
    print(f'--Name:{full_name}')
    print(f'--Salary:{salary}')
    print(f'KPI Score:{performance_score}')
    print(f'--Experience:{year_of_experience}')
    print('\nIT SYSTEM LOG')
    print(f'employee id | {type(id)}')
    print(f'employee_name|{type(full_name)}')
    print(f'current_salary|{type(salary)}')
    print(f'performance_score|{type(performance_score)}')
    print(f'experience_years|{type(year_of_experience)}')
    choice=input("Do you want to enter another employee(y/n)")
    if(choice=='n'):
        print("Đang tắt Kiosk")
        break