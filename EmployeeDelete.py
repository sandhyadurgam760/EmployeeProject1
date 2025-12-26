#EmployeeDelete.py<---Module Name
import pickle
def deleteemployee():
    with open("C:\\Sandhyaprojects\\Files\\EmployeeProj.data", "ab") as fp:
        records=list() #Outer Record for storing emp records
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #accept employee Number for Deleting
    found=False
    empno=int(input("Enter Employee Number to delete:"))
    for index in range(len(records)):
        if(records[index][0]==empno):
            found=True
            recindex=index
            break
    if(found):
        del records[recindex] # OR records.remove(records[recindex]) OR records.pop(recindex)
        with open("C:\\Sandhyaprojects\\Files\\EmployeeProj.data", "ab") as fp:
            for record in records:
                pickle.dump(record, fp)
        print("\tEmployee Deleted--verify!")
    else:
        print("Employee does not exist")

