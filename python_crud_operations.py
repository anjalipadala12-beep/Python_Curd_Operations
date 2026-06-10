import json 
class Crud:
    def __init__(self):
        self.lis = []
        with open('C:\\Users\\ksrg5\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Python 3.14\\python_projects\\data.json',"r") as f:
            self.lis = json.load(f)
        print("Hey This is Company Employee Details")
        print()


    def Emp_create(self):
        emp_id = int(input("Enter Employee Id: "))
        emp_name = input("Enter Employee Name: ")
        emp_city = input("Enter Employee City: ")

        self.dict = {
            'Emp_Id':emp_id,
            'Emp_Name':emp_name,
            'Emp_City':emp_city
            }

        self.lis.append(self.dict)

    def Emp_delete(self):
        id = int(input("Enter Emp Id that you want to delete :"))

        for obj in self.lis:
            if obj['Emp_Id'] == id:
                self.lis.remove(obj)

        return self.lis
    
    def Update(self):
        id = input("Enter the id which you want to update: ")
    
        for obj in self.lis:
            if obj["Emp_Id"] == id:
                while True:
                    print("1. Name 2.City 3.Exit")
                    op = int(input("which info do you want to update"))
                    if op == 1:
                        emp_name = input("Enter The Name: ")
                        obj["Emp_Name"] = emp_name
                    elif op == 2:
                        emp_city = input("Enter The City Name: ")
                        obj["Emp_City"] = emp_city
                    elif op == 3:
                        break
                    else:
                        print("Invalid Operation ..")
        return self.lis
                        




    def display(self):
        for obj in self.lis:
            print(obj)

obj = Crud()


while True:
    print("1.Create 2.Display 3.Delete 4.Update 5.Exit")
    op = int(input("Enter Any above Operation: "))

    if op == 1:
        obj.Emp_create()
    elif op == 2:
        obj.display()
    elif op == 3:
        obj.Emp_delete()
        print("Delete Successfully..")
    elif op == 4:
        obj.Update()
    elif op == 5:
        print("Exited Successfully!")
        break
    else:
        print("Invalid Operation ....")