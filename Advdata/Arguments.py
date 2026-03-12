#Positional Arguments:
def Power_off(num, pow):
    print(num ** pow)
Power_off(2, 3)
Power_off(3, 2) 

#Keyword Arguments:
def Power_off(num, pow):
    print(num ** pow)
Power_off(pow=3, num=2)    
Power_off(num=3, pow=2)    

#Default Arguments:
def Power_off(num, pow=2):
    print(num ** pow)
Power_off(5)
Power_off(5, 3)

#Variable Length Arguments:
def submit_details(*args):
    print(args)
submit_details('Mrinank', 'Kumar', 21, 'Engineer')    

#Variable Length Keyword Arguments:
def student_details(**kwargs):
    print(kwargs)
student_details(name='Mrinank', age=21, profession='Engineer')
    