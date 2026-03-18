import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
print("\n")
print("=======================================================")
print("..................HOSPITAL MANAGEMENT..................")
print("=======================================================")
print("\n")

    

while (True):
    print("==========")
    print("MAIN MENU:")
    print("==========")
    print("1. Paitent Records")
    print("2. Doctors Records ")
    print("3. Staff Records")
    print("4. Billing")
    print("5. Survey's")
    print("6. Exit")
    A=int(input("Enter Your Choice:"))
    if A==1:
        while (True):
            print("-----------Paitent Details-----------")
            print("1. ADD Paitent Detail")
            print("2. UPDATE Paitent Detail")
            print("3. All Paitent Records")
            print("4. Search For Specific Record")
            print("5. Exit")
            B=int(input ("Enter your choice:"))
            if B==1:
                while True:
                    print("____ADDING PAITENT DETAILS____")
                    ch3=int(input("ENTER 1.TO ADD PAITENT DETAILS (Press 0 to EXIT) :"))
                    if ch3==1:
                        Name=input("NAME OF PAITENT :-")
                        Date=input("DATE:-")
                        Cause=input("REPORT THE CONDITION:-")
                        DOB=input("PAITENT DATE OF BIRTH:-")
                        Age=input("ENTER THE AGE:-")
                        Gender=input("GENDER:-")
                        df = pd.read_csv("AddedPaitentDetails.csv")
                        new_row=pd.DataFrame({"Name":[Name],"Date":[Date],"Cause":[Cause],"DOB":[DOB],"Age":[Age],"Gender":[Gender]})
                        df = pd.concat([df,new_row], ignore_index=True)
                        df.to_csv("AddedPaitentDetails.csv", index=False)
                        print("New row added successfully!")
                    
                    if ch3==0:

                        break
                    print("YOU HAVE BEEN EXITED")
            if B==2:
                while True:
                    print("____UPDATING PAITENT DETAILS____")
                    A=int(input("ENTER(1 TO UPDATE ANY DATA) (0 TO EXIT)"))
                    if A==1:
                        df=pd.read_csv("P_details.csv")
                        print(df.columns)
                        column_to_update = input("\nEnter the column name you want to update: ")
                        row_index = input(f"\nEnter the row index where you want to update the value (0 to {len(df)-1}):")
                        row_index = int(row_index)
                        new_value = input("Enter the new value for '{column_to_update}': ")
                        df.loc[row_index,column_to_update] = new_value
                        df.to_csv('P_details.csv', index=False)
                        print("\nChanges saved successfully!")
                        print("DATAFRAME AFTER UPDATION:")
                        print(df)
                    if A==0:
                        print("YOU HAVE BEEN EXITED")
                        break
        

            if B==3:
                df=pd.read_csv("P_DETAIL.csv",index_col=0)
                print("All PAITENT RECORDS:-")
                print(df)
                
            if B==4:
                while True:
                    df=pd.read_csv('P_DETAIL.csv')
                    Ch3=int(input("ENTER(1 TO SEARCH ANY DATA) (0 TO EXIT)"))
                    if Ch3==1:
                        print(df)
                        print("SEARCH PAITENT RECORDS")
                        A=int(input("INDEX_number:"))
                        B=int(input("Column_number:"))
                        c=df.iat[A,B]
                        print(c)
                    if Ch3==0:
                        print("YOU HAVE BEEN EXITED")
                        break
                    
            elif B==5:
                print("YOU HAVE BEEN RETURED TO MAIN MENU")
                break
                    
                    
                
    elif A==2:
        while(True):
            print("-----------Doctor Records----------")
            print("1. ABOUT DOCTORS")
            print("2. ADD Doctor details")
            print("3. UPDATE CURRENT Doctore Detail")
            print("4. Exit")
            C=int(input("Enter number of choice  :"))
            if C==1:
                df1=pd.read_csv("D_DETAILS.csv")
                print(df1)
            if C==2:
                while True:
                    ch3=int(input("ENTER 1.TO ADD PAITENT DETAILS (Press 0 to EXIT) :"))
                    if ch3==1:
                        print("Adding Doctor Details")
                        D_Id=int(input("Enter Doctor ID:-"))
                        D_Name=input("Enter Doctor Name:-")
                        D_Age=int(input("Doctor Age:-"))
                        D_Department=input("Department:-")
                        D_Phone=int(input("Contact Number:-"))
                        df=pd.read_csv("D_DETAIL.csv",index_col=0)
                        new_row=pd.DataFrame({"D_Name":[D_Name],"D_Id":[D_Id],"D_Age":[D_Age],"D_Department":[D_Department],"D_Phone":[D_Phone]})
                        df = pd.concat([df,new_row],ignore_index=True)
                        df.to_csv("D_DETAIL.csv")
                        print(".....NEW DOCTOR RECORD ADDED SUCESSFULLY.....")
                    
                    if ch3==0:
                        break
            if C==3:
                while True:
                    print("____UPDATING DOCTOR RECORDS____")
                    
                    A=int(input("ENTER(1 TO UPDATE ANY DATA) (0 TO EXIT)"))
                    if A==1:
                        df=pd.read_csv("D_DETAILS.csv")
                        print(df)
                        print(df.columns)
                        column_to_update = input("\nEnter the column name you want to update: ")
                        row_index = input(f"\nEnter the row index where you want to update the value (0 to {len(df)-1}):")
                        row_index = int(row_index)
                        new_value = input(f"Enter the new value for '{column_to_update}': ")
                        df.loc[row_index, column_to_update] = new_value
                        df.to_csv('D_DETAILS.csv', index=False)
                        print("\nChanges saved successfully!")
                        print("DATAFRAME AFTER UPDATION")
                        print(df)
                    if A==0:
                        break
             
            if C==4:
                break
    elif A==3:
        while True:
            print("----------Staff Records----------")
            print("Working Staff")
            while True:
                df=pd.read_csv("Staff Detail.csv")
                print("1. TO EXTRACT ALL STAFF DETAILS")
                print("2. TO DELETE COLUMN FROM SATFF DATABASE")
                print("3. EXIT")
                Ch=int(input("ENTER YOUR CHOICE:"))
                if Ch==1:
                    print(df)
                if Ch==2:
                    print(df.columns)
                    df=pd.read_csv("Staff Detail.csv")
                    A=input("Enter Cloumn Name:")
                    df.drop(A,axis=1,inplace=True)
                    print("DATAFRAME AFTER DELETING A COLUMN")
                    print(df)
                if Ch==3:
                    break
            print("YOU HAVE BEEN EXITED")
            break
    elif A==4:
        while True:
            print("----------BILLING----------")
            print("Total Bill of the Individual Paitent")
            while True:
                print("Your Chooice")
                print("1.Individual Bill Recipt for all paitent")
                print("2.Exit")
                ch=int(input("Enter your choice:-"))
                if ch==1:
                    df=pd.read_csv("Hospitalbills.csv")
                    for(row,rowSeries)in df.iterrows():
                        print("Row Index:",row)
                        print("Containing:")
                        print(rowSeries)
                if ch==2:
                    break 
            break 
    elif A==5:
        
        while True:
            print("HOSPITAL SURVEY'S ")
            print("1. HOSPITAL DATA")
            print("2. Average Treatment Cost by Department Wise")
            print("3. Number of Patients per Doctor")
            print("4. Average Satisfaction Rating") 
            print("5. TO EXIT ")
            patients_df=pd.read_csv('P_DETAIL.csv')
            doctors_df=pd.read_csv("D_DETAILS.csv")
            survey_df = pd.read_csv("P_SURVEY.csv")
            hospital_data = pd.merge(patients_df, doctors_df, on="D_Id")
            
            Ch=eval(input("Enter Your choice:-"))
            if Ch==1:
                print("\nHOSPITAL DATA:",hospital_data)
            elif Ch==2:
                print("..........Average Treatment Cost Department Wise..........")
                avg_cost_by_disease = hospital_data.groupby("Disease ")["Treatment_cost"].mean()
                print("\nAverage Treatment Cost Department Wise:\n",avg_cost_by_disease)
                avg_cost_by_disease.plot(kind="bar",color="skyblue")
                plt.title("Average Treatment Cost Department Wise")
                plt.xlabel("Department")
                plt.ylabel("Average Treatment Cost")  
                plt.show()
            elif Ch==3:
                print("..........Number of Patients per Doctor..........")
                patients_per_doctor = hospital_data["D_Name"].value_counts()
                print("\nNumber of Patients by Doctor:\n", patients_per_doctor)
                patients_per_doctor.plot(kind="line",markersize=10,marker="*", color="skyblue")
                plt.ylabel("Number of Paitent")
                plt.xlabel("DOCTOR NAME")
                plt.title("Patients Per Doctor")
                plt.show()
            elif Ch==4:
                avg_satisfaction = survey_df["Satisfaction_Rating (1-5)"].mean()
                print("\nAverage Satisfaction Rating:", avg_satisfaction)
                
                survey_df["Satisfaction_Rating (1-5)"].plot(kind="hist",color="lightgreen")
                plt.title("Distribution of Patient Satisfaction Ratings")
                plt.xlabel("Satisfaction Rating")
                plt.ylabel("Frequency")
                plt.show()
            elif Ch==5:
                print("YOU HAVE SUCCESSFULLY EXITED")
                break
            else:
                print("\nENTER VALUE BETWEEN (1-5)")
    elif A==6:
        print("YOU HAVE SUCCESSFULLY EXITED THE PROGRAM")
        break
    else:
        print("\n","Enter Values between 1 and 7","\n")
