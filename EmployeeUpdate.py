#EmployeeUpdate.py<---Module Name
import pickle
def updateemployee():
    with open("C:\\Sandhyaprojects\\Files\\EmployeeProj.data", "ab") as fp:
        records=list() #Outer Record for storing emp records
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #accept employee Number for updating with new sal
    found=False
    empno=int(input("Enter Employee Number to update Salary:"))
    for index in range(len(records)):
        if(records[index][0]==empno):
            found=True
            recindex=index
            break
    if(found):
        newsal=float(input("Enter Employee New Salary:"))
        records[recindex][2]=newsal
        #Update the record to the file
        with open("C:\\Sandhyaprojects\\Files\\EmployeeProj.data", "ab") as fp:
            for record in records:
                pickle.dump(record,fp)
        print("\tEmployee Salary Updated--verify!")
    else:
        print("\tEmployee Does not Exist")
