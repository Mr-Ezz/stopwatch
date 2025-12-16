# creat hour digitle continye (hour:mint:secand)

from turtle import*

#creat arrg to continue all time

l_sec=0
l_min=0
l_hour=0

#  screen seting
window=Screen()#=>setiing screen 
window.bgcolor("lightyellow")
window.setup(width=500,height=300)
window.title("StopWatch")

#==>seting secands
sec=Turtle("arrow")
sec.color("orange")
sec.hideturtle()
sec.penup()
sec.goto(150,100)
sec.pensize(20)


#==>seting minute
minut=Turtle("turtle")
minut.color("blue")
minut.hideturtle()
minut.penup()
minut.goto(270,100)


#==>seting hours
hour=Turtle("square")
hour.color("green")
hour.hideturtle()
hour .penup()
# stopwatch عشان عمل السرعه او لو عايزها   
minut.speed("fastest")
sec.speed("fastest")

for _ in range(2):#لمده ساعتان فقط
        
        hour.goto(70,50)#في كل الوظائف عشان 
        hour.write(":",font=("Arial",48,"normal"))  #    تكتب:وبعدها تمسح الرقم القديم       
        hour.goto(90,50)#وتكتب المحتوي الجديد في نفس المكان المحدد
        hour.clear()#
        
        hour.write (l_hour)
        
        
        
        for _ in range(60):
            l_hour+=1
            l_min+=1
            
            # minut.goto(130,50)
            minut.goto(110,50)
            minut.clear()
            
            minut.write(l_min)
            
            if l_min==59:
                l_min=0
                            
                            
                            
            for _ in range(60):
                l_sec+=1
                sec.goto(122,50)
                
                sec.write(":",font=("Arial",48,"normal")) 
                sec.penup()           
                sec.goto(130,50)
                sec.clear()
                
                sec.write(l_sec)
                        
                if l_sec==59:# Stopwatch عشان تبداء من صفر وممكن تسيبها تبق  
                    l_sec=0

window.exitonclick()


