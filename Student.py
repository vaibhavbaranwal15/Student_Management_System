class student:
    all_students =[]
    def __init__(self,name,roll_number,student_number,percentage):
        self.name = name
        self.roll_number = roll_number
        self.student_number = student_number
        self.percentage = percentage
        

    def update_percentage(self,new_percentage):
       self.percentage = new_percentage
    
    def show_details(self):
       print(f"\n Show Student Details:")
       print(f"Name:{self.name}")
       print(f"Roll Number:{self.roll_number}")
       print(f"Student Number :{self.student_number}")
       print(f"Percentage :{self.percentage}")

    def get_grade(self):
      if self.percentage >= 90:
          return "A+"
      elif self.percentage >= 75:
          return "A"
      elif self.percentage >= 60:
          return "B"
      elif self.percentage >= 50:
          return "C"
      else:
          return "Fail"   
        
         
    @classmethod
    def find_student_by_roll(cls,roll):
       for student in cls.all_students:
          if student.roll_number == roll:
             return student
       return None
         

    @classmethod
    def add_students(cls):
       name = input("Enter Student name :")
       roll = input("Enter Student roll number:")
       student_number = int(input("Enter the Student number :"))
       percentage = int(input("Enter Student percentage :"))
       student = cls(name,roll,student_number,percentage)
       cls.all_students.append(student)
       print(f"Student {name} added successfully!")

    @classmethod
    def  update_students_percentage(cls):
       roll = input("Enter the roll number to update percentage : ")
       student = cls.find_student_by_roll(roll)
       if(student):
          new_percentage = int(input("Enter new percentage:"))
          student.update_percentage(new_percentage)
          print(f"Percentage for {student.name} updated successfully !")
       else:
          print("Student not found.")

    @classmethod
    def show_all_students(cls):
      if not cls.all_students:
         print("No student found.")
         return

      print("\n{:<15}{:<15}{:<15}{:<12}{:<10}".format(
          "Name", "Roll No", "Student No", "Percentage","Grade"))
      print("-" * 55)

      for student in cls.all_students:
          print("{:<15}{:<15}{:<15}{:<12}{:<10}".format(
             student.name,
             student.roll_number,
             student.student_number,
             student.percentage,
             student.get_grade()
            )) 

    @classmethod
    def delete_student(cls):
       roll = input("Enter the roll number to delete: ")

       student = cls.find_student_by_roll(roll)

       if student:
           cls.all_students.remove(student)
           print(f"Student {student.name} deleted successfully!")
       else:
           print("Student not found.") 

    @classmethod
    def total_students(cls):
      print(f"Total Students: {len(cls.all_students)}")       

    @classmethod
    def search_student(cls):
       roll = input("Enter roll number to search: ")
       student = cls.find_student_by_roll(roll)

       if student:
            student.show_details()
       else:
            print("Student not found.")             
def menu():
        while(True):
              print("\n$$$$$$$$$$$$$$$$ Student Management System #################\n")   
              print("1.Add Student")
              print("2.Update Percentage")
              print("3.Show All Student")
              print("4.Search Student")
              print("5.Total Students")
              print("6.Delete")
              print("7.Exit")

              choice = input("Enter your option(1-7) =")
              if(choice == '1'):
                student.add_students()
              elif(choice == '2'):
                student.update_students_percentage()
              elif(choice == '3'):
                student.show_all_students()
              elif(choice =='4'):
                 student.search_student()
              elif(choice=='5'):
                 student.total_students()     
              elif(choice =='6'):
                student.delete_student()
              elif(choice=='7'):
               print("Exiting Student Management System. Goodbye!!@@##$$")
               break
              else:
               print("Invalid choice.Please try again.")

if __name__ == "__main__":
   menu()        # it is main file        
       



