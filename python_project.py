# class Bank_System:

#     def __init__(self):  #In this init Method we are initializing customer details by using dictionary 

#         self.dict={
#             "Bank_Name":"State Bank of India",
#             "Branch_Name": "Nanakramguda Financial District",
#             "IFSC_Code": "SBIN0001234",
#             "Branch_Code": "001234",
#             "Address": "Nanakramguda, Hyderabad, Telangana",
#             "Contact_Number": "+91-40-12345678",
#             "Email": "nanakramguda@sbi.co.in",
#             "Services": ["Savings Account", "Current Account", "Loans", "Net Banking", "Mobile Banking"],
#             "Established_Year": 1955,
#             "Manager_Name": "Mr. Ramesh Kumar"
#         }

#         self.dict_1={
#             "Account no":48959338932,
#             "IFSC ":"SBIN0001234",
#             "Name":"K Santhosh",
#             "Age ":22,
#             "Account_Type":"Savings Account",
#             "Current_Balance":172000,
#             "Mobile_Number":"+91 7944939757",
#             "Email ":"Santhosh@gmail.com",
#             "City":"Hyderabad"
#             }
        
#         self.dict_2={
#             "Account no":85693943893,
#             "IFSC ":"SBIN0001234",
#             "Name":"K RaviTeja",
#             "Age ":24,
#             "Account_Type":"Salary Account",
#             "Current_Balance":69000,
#             "Mobile_Number":"+91 6846894689",
#             "Email ":"Raviteja@gmail.com",
#             "City":"Kakinada"}
        
#         self.dict_3={
#             "Account no":79333257883,
#             "IFSC ":"SBIN0001234",
#             "Name":"M Bala Nagendra",
#             "Age ":26,
#             "Account_Type":"Savings Account",
#             "Current_Balance":55000,
#             "Mobile_Number":"+91 9939533581",
#             "Email ":"Balu@gmail.com",
#             "City":"Bangalore"}
        
#         self.dict_4={
#             "Account no":63658368399,
#             "IFSC ":"SBIN0001234",
#             "Name":"Ganaa",
#             "Age ":27,
#             "Account_Type":"Savings Account",
#             "Current_Balance":120000,
#             "Mobile_Number":"+91 8395839593",
#             "Email ":"Gana@gmail.com",
#             "City":"Chennai"
#             }


#     def Bank_details(self):

#         print()
#         for i,j in self.dict.items():
#             print(f"{i}  :  {j}")
#         print()


    


#     def info(self):  # In this info method we are accessing details of Customers Information
        
#         print("Select the name that you get the details 1.Santhosh 2.Raviteja 3.Bala 4.Gana 5.exit")
#         print()

#         while True:
#             d=int(input("Enter id number: "))
#             if d==1:
#                 for i,j in self.dict_1.items():
#                     print(f"{i}  : {j}")
#                 print()
#             elif d==2:
#                 for i,j in self.dict_2.items():
#                     print(f"{i}  : {j}")
#                 print()
#             elif d==3:
#                 for i,j in self.dict_3.items():
#                     print(f"{i}  : {j}")
#                 print()
#             elif d==4:
#                 for i,j in self.dict_4.items():
#                     print(f"{i}  : {j}")
#                 print()
#             elif d==5:
#                 print("Exiting From Customer Details Section....")
#                 print("Thank you......")
#                 break



#     def Current_balance_Check(self):  #Chech Bank Balance

#         print("Which Account Money would you like check the balance 1.Santhosh 2.Raviteja 3.Bala 4.Gana 5.exit")
#         print()
#         while True:
#             n=int(input("Enter any Above Id's "))
#             if n==1:
#                 print(f"Name:-Santhosh  Your Bank balance is {self.dict_1["Current_Balance"]}")
#                 print()
#             elif n==2:
#                 print(f"Name:-RaviTeja  Your Bank balance is {self.dict_2["Current_Balance"]}")
#                 print()
#             elif n==3:
#                 print(f"Name:-Balu  Your Bank balance is {self.dict_3["Current_Balance"]}")
#                 print()
#             elif n==4:
#                 print(f"Name:-Ganaa  Your Bank balance is {self.dict_4["Current_Balance"]}")
#                 print()
#             elif n==5:
#                 print("Exiting... from Bank balance Section")
#                 break




#     def deposit(self):   #Deposit the Amount to customer account 

#         print("In Which Account Money should be Depsoited 1.Santhosh 2.Raviteja 3.Bala 4.Gana 5.exit")
#         print()
#         while True:
#             n=int(input("Select Above Option: "))
#             if n==1:
#                 m=int(input("Enter Amount: "))
#                 self.dict_1["Current_Balance"]+=m
#                 print(f"Amount Credited {m} to Santhosh Current Balance is {self.dict_1["Current_Balance"]}")

#             elif n==2:
#                 m=int(input("Enter Amount: "))
#                 self.dict_2["Current_Balance"]+=m
#                 print(f"Amount Credited {m} to RaviTeja Current Balance is {self.dict_2["Current_Balance"]}")
            
#             elif n==3:
#                 m=int(input("Enter Amount: "))
#                 self.dict_3["Current_Balance"]+=m
#                 print(f"Amount Credited {m} to Balu Current Balance is {self.dict_3["Current_Balance"]}")
            
#             elif n==4:
#                 m=int(input("Enter Amount: "))
#                 self.dict_4["Current_Balance"]+=m
#                 print(f"Amount Credited {m} to Ganaa Current Balance is {self.dict_4["Current_Balance"]}")
            
#             else:
#                 print("Exiting ... From Deposit Section")
#                 break
            
        
#     def WithDraw(self):
        
#         print("From Which Account Money should be WithDrawal 1.Santhosh 2.Raviteja 3.Bala 4.Gana 5.exit")
#         print()
#         while True:
#             n=int(input("Select Above Option: "))
#             if n==1:
#                 m=int(input("Enter Amount: "))
#                 if m<=17200:
#                     self.dict_1["Current_Balance"]-=m
#                     print(f"Amount Deposit {m} from Santhosh Current Balance is {self.dict_1["Current_Balance"]}")
#                 else:
#                     print("Insufficient Funds")
#                     print()
#                     ch=input("Would you like Check Your Balance yes or no: ")
#                     if ch=="yes":
#                         print(f"Name:-Santhosh  Your Bank balance is {self.dict_1["Current_Balance"]}")
#                         print()

            

#             elif n==2:
#                 m=int(input("Enter Amount: "))
#                 if m<=69000:
#                     self.dict_2["Current_Balance"]-=m
#                     print(f"Amount Deposit {m} from RaviTeja Current Balance is {self.dict_2["Current_Balance"]}")
#                 else:
#                     print("Insufficient Funds")
#                     print()
#                     ch=input("Would you like Check Your Balance yes or no: ")
#                     if ch=="yes":
#                         print(f"Name:-RaviTeja  Your Bank balance is {self.dict_2["Current_Balance"]}")
#                         print()
            
#             elif n==3:
#                 m=int(input("Enter Amount: "))
#                 if m<=55000:
#                     self.dict_3["Current_Balance"]-=m
#                     print(f"Amount Deposit {m} from Balu Current Balance is {self.dict_3["Current_Balance"]}")
#                 else:
#                     print("Insufficient Funds")
#                     print()
#                     ch=input("Would you like Check Your Balance yes or no: ")
#                     if ch=="yes":
#                         print(f"Name:-Balu  Your Bank balance is {self.dict_3["Current_Balance"]}")
#                         print()
            
#             elif n==4:
#                 m=int(input("Enter Amount: "))
#                 if m<=120000:
#                     self.dict_4["Current_Balance"]-=m
#                     print(f"Amount Deposit {m} from Ganaa Current Balance is {self.dict_4["Current_Balance"]}")
#                 else:
#                     print("Insufficient Funds")
#                     print()
#                     ch=input("Would you like Check Your Balance yes or no: ")
#                     if ch=="yes":
#                         print(f"Name:-Ganaa  Your Bank balance is {self.dict_4["Current_Balance"]}")
#                         print()
            
#             else:
#                 print("Exiting ... From With Drawal Section")
#                 break





#     def loan(self):

#         print('''Select the type of loan
#               1. Home Loan
#               2. Loan against Property
#               3. Gold Loan
#               4. Exit''')
#         while True:
#             m=int(input("Enter above option: "))

#             if m==1:
#                 op=input("If you want let me demonstrate the example how home loan works yes or no: ")
#                 if op=="yes":
#                     n=int(input("Enter the amount value of home: "))
#                     principal = int((n*60)/100)
#                     print(f"The Amount you get from you entered value {principal}")
#                     monthly_rate =  8 / (12 * 100)     # Total number of months
#                     months = 5 * 12       # EMI formula 
#                     emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)  # Example usage
#                     total_payment = emi * 5 * 12
#                     interest_payment = total_payment - principal

#                     print(f"\nMonthly EMI: ₹{emi:,.2f}")
#                     print(f"Total Payment over 5 years: ₹{total_payment:,.2f}")
#                     print(f"Total Interest Paid: ₹{interest_payment:,.2f}")
#                 else:
#                     print("you can get 60% of Money as a Loan")
#                     print("8% interest")

#             if m==2:
#                 op=input("If you want let me demonstrate the example how loan against property works yes or no: ")
#                 if op=="yes":
#                     n=int(input("Enter the amount value of property: "))
#                     principal = int((n*75)/100)
#                     print(f"The Amount you get from you entered value {principal}")
#                     monthly_rate =  14 / (12 * 100)     # Total number of months
#                     months = 5 * 12       # EMI formula 
#                     emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)  # Example usage
#                     total_payment = emi * 5 * 12
#                     interest_payment = total_payment - principal

#                     print(f"\nMonthly EMI: ₹{emi:,.2f}")
#                     print(f"Total Payment over 5 years: ₹{total_payment:,.2f}")
#                     print(f"Total Interest Paid: ₹{interest_payment:,.2f}")

#                 else:
#                     print("you can get 75% of Money as a Loan based on the value of the property")
#                     print("14% interest")

#             if m==3:
#                 print("You Need to pay within the Year otherwise the Bank will not return the Gold..")
#                 op=input("If you want let me demonstrate the example how Gold Loan works yes or no: ")
#                 if op=="yes":
#                     n=int(input("Enter the Value of the Gold: "))
#                     principal = int((n*80)/100)
#                     print(f"The Amount you get from you entered value {principal}")
#                     monthly_rate = 3 / (12*100)
#                     months =  12
#                     emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1) 
#                     total_payment = emi * 12
#                     interest_payment = total_payment - principal

#                     print(f"\nMonthly EMI: ₹{emi:,.2f}")
#                     print(f"Total Payment over 5 years: ₹{total_payment:,.2f}")
#                     print(f"Total Interest Paid: ₹{interest_payment:,.2f}")
#                 else:
#                     print("You Need to pay within the Year otherwise the Bank will not return the Gold..")
#                     print("you can get 80% of Money as a Loan based on the value of the property")
#                     print("3% interest")



#             if m==4:
#                 print("Exiting From Loans Section....")
#                 break

                



# obj=Bank_System()

# print("Welcome to our Bank ....")
# print('''How can we help you 
#           press 1 to get Bank Details
#           press 2 to get Customer Details
#           press 3 to get Loan Details
#           press 4 to Deposit the Money to Account
#           press 5 to WithDraw Money From Account
#           press 6 to Check the Balance
#           press 7 to Exit''')

# while True:
    
#     print()

#     n=int(input("Press above shown options: "))
#     if n==1:
#         obj.Bank_details()

#     elif n==2: 
#         obj.info()

#     elif n==3:
#         obj.loan()
    
#     elif n==4:
#         obj.deposit()
    
#     elif n==5:
#         obj.WithDraw()

#     elif n==6:
#         obj.Current_balance_Check()

#     elif n==7:
#         print("Exiting...")
#         print("Visit again")
#         break







import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 1. Sample dataset (you can replace with CSV later)
data = {
    "Player": ["Virat Kohli", "Rohit Sharma", "Jasprit Bumrah", "Hardik Pandya", "KL Rahul"],
    "Opponent": ["Australia", "England", "Pakistan", "South Africa", "Sri Lanka"],
    "Venue": ["Sydney", "Mumbai", "Dubai", "Cape Town", "Colombo"],
    "Runs": [45, 72, 12, 36, 28],
    "Balls": [38, 50, 10, 25, 22],
    "StrikeRate": [118.4, 144.0, 120.0, 144.0, 127.2]
}

df = pd.DataFrame(data)

print(df)
print()

# 2. Feature selection (numerical only for simplicity)
X = df[["Balls", "StrikeRate"]]   # independent variables
y = df["Runs"]                    # target variable

# 3. Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(X_train)
print()
print(y_train)
print()
print(X_test,y_test)

# 4. Model training
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Prediction
predictions = model.predict(X_test)

print("Actual Runs:", list(y_test))
print("Predicted Runs:", predictions)
