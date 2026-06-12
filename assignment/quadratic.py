import tkinter as tk

r=tk.Tk()
r.title('Quadratic Solver')
r.geometry('400x350')

a=tk.StringVar()
b=tk.StringVar()
c=tk.StringVar()
ans=tk.StringVar(value='Enter numbers')

def s():
    try:
        A=float(a.get()); B=float(b.get()); C=float(c.get())
        d=B*B-4*A*C
        if A==0: ans.set("a cannot be zero"); return
        if d>0:
            x1=(-B+d**0.5)/(2*A); x2=(-B-d**0.5)/(2*A)
            ans.set(f"x1={x1:.2f} x2={x2:.2f}")
        elif d==0:
            x=-B/(2*A)
            ans.set(f"x={x:.2f} twice")
        else:
            r1=-B/(2*A); j=(-d)**0.5/(2*A)
            ans.set(f"x={r1:.2f}+{j:.2f}j x={r1:.2f}-{j:.2f}j")
    except: ans.set("Invalid input")

def rs(): a.set(''); b.set(''); c.set(''); ans.set('Enter numbers')

tk.Label(r, text='a x²:').pack(pady=(20,5))
tk.Entry(r, textvariable=a).pack()
tk.Label(r, text='b x:').pack(pady=(10,5))
tk.Entry(r, textvariable=b).pack()
tk.Label(r, text='c:').pack(pady=(10,5))
tk.Entry(r, textvariable=c).pack()
tk.Button(r, text='Solve', command=s).pack(pady=(20,5))
tk.Button(r, text='Reset', command=rs).pack(pady=5)
tk.Label(r, textvariable=ans).pack(pady=20)

r.mainloop()