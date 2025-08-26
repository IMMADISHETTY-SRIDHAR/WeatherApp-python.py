from tkinter import *
from tkinter import ttk
import requests

def get_weather():
   
            # Using OpenWeatherMap API
    api_key = "7384496087e5e87b7215417c178e8dd6"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={selected_state},India&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()  
    w_label1= config.(text=data["weather"][0]["main"])
    desc_labell.config(text=data["weather"][0]["description"])
    temp_label1.config(text=str(data["main"]["temp"]-273.15))
    per_label1.config(text=data["main"]["pressure"])

win=Tk()

win.title("Sridhar Tech")
win.config(bg="Green")
win.geometry("500x570")

name_label=Label(win,text="Sridhar Weather App",font=("Times New Roman",30,"bold"),bg="white",fg="black")
name_label.place(x=25,y=60,height=50,width=450)

list_name=["Andhra Pradesh","Arunachal Pradesh ","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana","Himachal Pradesh","Jammu and Kashmir","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana","Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Andaman and Nicobar Islands","Chandigarh","Dadra and Nagar Haveli","Daman and Diu","Lakshadweep","National Capital Territory of Delhi","Puducherry"]

com=ttk.Combobox(win,text="Select State",values=list_name, font=("Times New Roman",20,"bold"))
com.place(x=25,y=120,height=50,width=450)

#left side labels
w_label=Label(win,text="Weather Climate",font=("Times New Roman",20,"bold"),bg="white",fg="black")
w_label.place(x=25,y=260,height=50,width=210)

desc_label=Label(win,text="Weather Description",font=("Times New Roman",18,"bold"),bg="white",fg="black")
desc_label.place(x=25,y=330,height=50,width=210)

temp_label=Label(win,text="Temperature",font=("Times New Roman",20,"bold"),bg="white",fg="black")
temp_label.place(x=25,y=400,height=50,width=210)

per_label=Label(win,text="Pressure",font=("Times New Roman",20,"bold"),bg="white",fg="black")
per_label.place(x=25,y=470,height=50,width=210)

# Right side labels
w_label1=Label(win,text="",font=("Times New Roman",18,"bold"),bg="white",fg="black")
w_label1.place(x=250,y=260,height=50,width=210)

desc_label1=Label(win,text="",font=("Times New Roman",18,"bold"),bg="white",fg="black")
desc_label1.place(x=250,y=330,height=50,width=210)

temp_label1=Label(win,text="",font=("Times New Roman",20,"bold"),bg="white",fg="black")
temp_label1.place(x=250,y=400,height=50,width=210)

per_label1=Label(win,text="",font=("Times New Roman",20,"bold"),bg="white",fg="black")
per_label1.place(x=250,y=470,height=50,width=210)




#Button

done_button=Button(win,text="Done",font=("Times New Roman",20,"bold"),bg="white",fg="black",command=get_weather)
done_button.place(x=200,y=190,height=50,width=100)

win.mainloop()
