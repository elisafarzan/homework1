student_list =[
       {
            "student_name" : "elisa" ,
        "student_id" : 1 ,
        "grades" : [18 , 19 ,20,17],
    },
    {
        "student_name" : "paria" ,
        "student_id" : 2 ,
        "grades" : [14,15,17,20]
    },
    {
        "student_name" : "nafise" ,
        "student_id" : 3 ,
        "grades" : [11,12,20,18]
    }
]
def calculate_student_gpa(grades): 
    total = sum(grades)
    num=len(grades)
    avg=total/num
    return avg 

for value in student_list:
   x= calculate_student_gpa(value["grades"])
   print(f"name={value['student_name']} , avg={x}") 
