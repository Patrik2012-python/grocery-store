from tkinter import *
#this will create output window
window = Tk()

#a title for the window
window.title('memorizer app')
#window size
window.geometry('750x750')
#bg color
window.configure(bg='white')

apple= 0.49
chicken= 8.59
wheat= 1.49

def configure_cost():
    apple_amount=int(apple_quantity.get())
    chicken_amount=int(chicken_quantity.get())
    wheat_amount=int(wheat_quantity.get())
    price1= apple*apple_amount
    price2=chicken*chicken_amount
    price3=wheat*wheat_amount
    total_cost= round(price1+price2+price3,2)
    total_cost_label.configure(text= str(total_cost)+'$')

    

    












heading= Label(window,text=' Welcome to Tesco',fg='black',bg='sky blue',font=('Ariel',25,'bold'))
heading.place(x=220,y=20)

apple_label= Label(window,text='Apples',bg='light green',font=('Ariel',30,'bold'))
apple_label.place(x=50,y=150)

apple_quantity= Spinbox(window,bg='light green',font=('Ariel',30,'bold'),values=(0,1,2,3,4,5,6,7,8,9,10))
apple_quantity.place(x=250,y=150)


chicken_label= Label(window,text='Chicken',bg='pink',font=('Ariel',30,'bold'))
chicken_label.place(x=50,y=250)

chicken_quantity= Spinbox(window,bg='pink',font=('Ariel',30,'bold'),values=(0,1,2,3,4,5,6,7,8,9,10))
chicken_quantity.place(x=250,y=250)



wheat_label= Label(window,text='Wheat',bg='wheat',font=('Ariel',30,'bold'))
wheat_label.place(x=50,y=350)

wheat_quantity= Spinbox(window,bg='wheat',font=('Ariel',30,'bold'),values=(0,1,2,3,4,5,6,7,8,9,10))
wheat_quantity.place(x=250,y=350)

buy_button= Button(window,text='Buy',bg='light blue',font=('Ariel',25,'bold'),command= configure_cost)
buy_button.place(x=320,y=450)

total_cost_label= Label(window,bg='wheat',font=('Ariel',25,'bold'))
total_cost_label.place(x=200,y=575)

















window.mainloop()


