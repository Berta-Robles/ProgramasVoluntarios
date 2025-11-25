# Este programa sirve para ...
def programa_1():
    num = input("Introduce un número: ")
    sum_nums=0
    num2 = input("Introduce otro número ")
    for i in range(9):
        sum_nums = num + num2
        max_nums=0
        max_num=True
        while (max_num==True):
            max_nums = max_nums+num
            if(num>max_num):
                max_nums=0
                max_nums=max_num+num2
                max_num=False
    print("The largest number is: "+str(max_nums) )
    print("The average is: "+str(sum_nums/2))
programa_1()
