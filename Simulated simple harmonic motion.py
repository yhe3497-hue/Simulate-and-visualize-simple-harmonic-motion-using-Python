from tkinter import ttk      
import cmath
import tkinter as tk 
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from tkinter import messagebox as msgbox
import sqlite3 as s
import pandas as pd
from PIL import ImageTk,Image
def sl():
    global a,b,c
    w_1=tk.Toplevel()                                                      
    w_1.title('資料設定')
    w_1.geometry("370x370")
    a=tk.IntVar()
    b=tk.IntVar() 
    c=tk.IntVar() 
    tk.Label(w_1, text='請輸入振幅A（m）:',font='12').place(x=10,y=35)    
    tk.Entry(w_1, width=10, textvariable=a).place(x=280,y=39)
    tk.Label(w_1, text='請輸入頻率f（Hz）：',font='12').place(x=10,y=75)
    tk.Entry(w_1, width=10, textvariable=b).place(x=280,y=80)
    tk.Label(w_1, text='請輸入初始相位φ（rad）:',font='12').place(x=10,y=105)
    tk.Entry(w_1, width=10, textvariable=c).place(x=280,y=110)
    tk.Button(w_1,text ='確定', command=cheak).place(x=170,y=155)
    w_1.mainloop()
def cheak():
    msgbox.showinfo("模型建立", f"模型建立完成")
def v():
    global omega,A,f,phi
    w_2=tk.Toplevel()                                                      
    w_2.title('簡諧運動圖形')
    w_2.geometry("500x500")
    A=a.get()
    f=b.get()
    phi=c.get()
    t = np.linspace(0, 5, 500)  # 模擬 5 秒
    omega = 2 * np.pi * f  # 角頻率 ω = 2πf
    x = A * np.cos(omega * t + phi)
    fig = plt.figure(figsize=(5, 4), dpi=100)
    #fig=plt.figure(figsize=(4, 3))
   # plt.figure(figsize=(10,5))
    plt.plot(t, x, label=f"A={A}, f={f}Hz, φ={phi} rad")
    plt.axhline(0, color='gray', linestyle='-')
    plt.xlabel("時間 t (s)")
    plt.ylabel("位移 x (m)")
    plt.title("簡諧運動模擬")
    plt.legend()
    plt.grid(True)
    #plt.show()
    canvas = FigureCanvasTkAgg(fig, master=w_2)#提供了在tkinter嵌入Matplotlib圖形的方法
    canvas.draw()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)#我不會，照抄
    w_2.mainloop()
def ex():
    global a2
    a2=tk.IntVar()
    w_3=tk.Toplevel()                                                      
    w_3.title('預測')
    w_3.geometry("300x200")
    #w_1.config(bg='#FF8800')ax+by+c=0
    tk.Label(w_3, text='請輸入預測時間（s）',font='40').place(x=50,y=10)    
    tk.Entry(w_3, width=10, textvariable=a2).place(x=30,y=39)
    tk.Button(w_3,text ='確定', command=cheak_two).place(x=150,y=50)
    w_3.mainloop()   
def cheak_two():
    T_predict=a2.get()
    x_predict = A * np.cos(omega * T_predict + phi)
    msgbox.showinfo("模型建立", f"在 t = {T_predict} 秒 時，預測位置 x = {x_predict:.3f} m")


win = tk.Tk()
win.title('以Python模擬簡諧運動')
win.geometry('400x300')#寬*高
menu = tk.Menu(win)#產生第一層功能表    
win.config(menu=menu)#綁定功能表
maintain_menu = tk.Menu(menu,tearoff = False)  # 建立子選單，tearoff = False不要有虛線
menu.add_cascade(label="單位設定",menu=maintain_menu)#設定子選單的名稱
maintain_menu.add_command(label="輸入",command=sl)#增加子選單內第一個項目
view_menu = tk.Menu(menu,tearoff = False)  # 建立子選單，tearoff = False不要有虛線
menu.add_cascade(label="視覺化",menu=view_menu)#設定子選單的名稱
view_menu.add_command(label="結果與視覺化",command=v)
ex_menu = tk.Menu(menu,tearoff = False)  # 建立子選單，tearoff = False不要有虛線
menu.add_cascade(label="預測",menu=ex_menu)#設定子選單的名稱
ex_menu.add_command(label="預測",command=ex)
win.mainloop()
