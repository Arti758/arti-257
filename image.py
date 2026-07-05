from tkinter import *
root=Tk()
c=Canvas(root,bg="white",height=300,width=700,cursor="pencil")
f1=PhotoImage("C:\Users\CEL\Downloads\Boats.ppm")
id=c.create_image(500,200,anchor=NE,image=f1)
c.pack()
root.mainloop()
