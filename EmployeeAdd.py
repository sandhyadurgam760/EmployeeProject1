#EmployeeAdd.py<----Module Name
import pickle
def addemployee():
    with open("C:\\Sandhyaprojects\\Files\\EmployeeProj.data","ab") as fp:
        try:
            print("-" * 40)
            eno = int(input("Enter Employee Number:"))
            ename = input("Enter Employee Name:")
            sal = float(input("Enter Employee Salary:"))
            print("-" * 40)
            # place the employee values in list object
            lst = list()
            lst.append(eno)
            lst.append(ename)
            lst.append(sal)
            # save the employee object into file by using dump()
            pickle.dump(lst,fp)
            print("\tEmployee Data Saved Successfully in File")
        except ValueError:
            print("\tDon't enter alnums,strs and symbols for sno,sal")
#Main Program
addemployee()
