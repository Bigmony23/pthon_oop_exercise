import requests
import json
import pprint



class Person():
    def __init__(self, first_name, last_name, age,email,day,month,year):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.day = day
        self.month = month
        self.year = year


    @property
    def birthday(self):
        return f'{self.day} {self.month} {self.year}'

    def get_info(self):
        return f'{self.first_name} {self.last_name} {self.age} years old  email:{self.email}  birthday {self.birthday}'

    def get_life_path_number(self):
        total=0
        birthday = [self.birthday]
        birthday=self.birthday.split()
        for birth in birthday:
            birth=int(birth)
            while birth>0:
                digit=birth%10
                total+=digit
                birth//=10
            while total>9:
                temp=total
                total=0
                while temp>0:
                    total+=temp%10
                    temp//=10

        return str(total)



    def get_info_by_number(self,number):
        with open('D:\ZeroTo\ZeroToNew\pythonProject\OOP_exercise\Hayot Yo’li.txt','r',encoding='utf-8') as f:
            file=f.read()
            file=file.replace("\n",'').lstrip('\ufeff')
            file=file.split('#')
            life_dict={}
            for i in file:
                i=i.strip()
                if not i:
                    continue
                if '-' not in i:
                    continue
                num,text=i.split('-',1)
                life_dict[num.strip()]=text.strip()
        paragraphs=life_dict[number].split('.')
        for p in paragraphs:
            print(p.strip())
            print()





person1=Person('Jon',"Doe",20,'example@gmail.com',21,5,22)
print(person1.get_info())
life_path_number=person1.get_life_path_number()
print(person1.get_life_path_number())
person1.get_info_by_number(life_path_number)








