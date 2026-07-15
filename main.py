from student import Student

students = [] 

while True:
     print("\n========Student Management System========")
     print("1. ADD Student")
     print("2. Display Students")
     print("3. Search Student")
     print("4. Update Student")
     print("5. Delete Student")
     print("6. Exit")
     
     choice = input("Enter your choice:")

     if choice == "1":
           try:
                 n = int(input("How many students do you want to add? "))
                 with open("data.txt", "a") as file:
                       for i in range(n):
                             print(f"\nEnter Details of Student {i+1}")
                             roll_no = int(input("Enter Roll No.: "))
                             name = input("Enter Name: ")
                             age = int(input("Enter Age: "))
                             course = input("Enter Course: ")
                             
                             s = Student(roll_no, name, age, course)
                             
                             students.append(s)
                             file.write(s.to_file())
                 print("\nStudents Added Successfully!")
           except ValueError:
                print("Invalid input! Please enter numeric values for Roll No. and Age.")



     elif choice == "2":
           try:
                 with open("data.txt", "r") as file:
                    
                       print("\n========== Student Details ==========\n")
                       found = False
                       
                       for line in file:
                             student = Student.from_file(line)
                             student.display()
                             print("---------------------------")
                             found = True
                             
                       if not found:
                             print("No Student Record Found!")

           except FileNotFoundError:
                 print( "data.txt file not found.")

           except Exception as e:
                print("Error:", e)


     elif choice == "3":
           try:
                 search_roll = input("\nEnter Roll Number to Search:")
                 found = False
                 
                 with open("data.txt", "r") as file:
                       for line in file:
                             
                             student_obj = Student.from_file(line)
                             if str(student_obj.roll_no) == search_roll:
                                   print("\nStudent Found")
                                   student_obj.display()
                                   found = True
                 if not found:
                       print("Student Not Found")

           except FileNotFoundError:
                 print("No student records found.")

           except Exception as e:
                print("Error:", e)

                

     elif choice == "4":
          update_roll = input("\nEnter Roll Number to Update:")
          updated = False
          student = []
          with open("data.txt","r") as file:
               for line in file:
                    student_obj = Student.from_file(line)
                    
                    if str(student_obj.roll_no) == update_roll:
                         print("Student Found!")
                         name = input("Enter New Name:")
                         age = int(input("Enter New Age:"))
                         course = input("Enter New Course:")
                         
                         new_student = Student(int(update_roll),name,int(age),course)
                         student.append(new_student.to_file())
                         updated = True
                    else:
                         student.append(student_obj.to_file())
          with open("data.txt", "w") as file:
               file.writelines(student)
          if updated:
               print("Student Updated Successfully!")
          else:
               print("Student Not Found!")

     elif choice == "5":
          delete_roll = input("\nEnter Roll Number to Delete:")
          deleted =False
          student = []
          
          with open("data.txt","r") as file:
               for line in file:
                    student_obj = Student.from_file(line)
                    
                    if str(student_obj.roll_no) == delete_roll:
                         deleted = True
                         print("Student Deleted Successfully")
                    else:
                         student.append(student_obj.to_file())
          with open ("data.txt","w") as file:
               file.writelines(student)
          if not deleted:
               print("Student not Found")


     elif choice == "6":
          print("Thank You!")
          break
     else:
          print("Invalid Choice")





