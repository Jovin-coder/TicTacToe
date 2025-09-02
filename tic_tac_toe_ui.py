import tkinter as tk
from tkinter import Button,Frame
import tic_tac_toe_actions as tta
import outro_ui as ou

class TicTacToeUi:
    def __init__(self):
        self.frame = None
        self.tta_actions = tta.TicTacToeActions()
        self.outro = ou.OutroUi()
    
    
    # def create_ui(self):
    #     self.window = Tk()
    #     self.window.geometry("350x350")
    #     self.window.title("DENNY'S TIC TAC TOE")
    #     self.window.resizable(False,False)

    #     self.append_buttons_to_ui ()
    #     self.window.mainloop()
    def show_outro_ui(self, result):
        self.frame.grid_forget()
        children_list = self.frame.winfo_children()
        for children in children_list:
            children.destroy()
        self.outro.who_won(self.frame, result)
    
    def take_actions (self, btn, btn_index):
        result = self.tta_actions.show_actions(btn_index)
        if(result == "x" or  result == "o"):
            btn.config(text=result, state=tk.DISABLED)
            return
        self.change_all_button_state(tk.DISABLED)
        self.show_outro_ui(result)
            
    
    def change_all_button_state(self, btn_state):
        self.button_1.config(state=btn_state)
        self.button_2.config(state=btn_state)
        self.button_3.config(state=btn_state)
        self.button_4.config(state=btn_state)
        self.button_5.config(state=btn_state)
        self.button_6.config(state=btn_state)
        self.button_7.config(state=btn_state)
        self.button_8.config(state=btn_state)
        self.button_9.config(state=btn_state)

        
    def append_buttons_to_ui(self,frame):
        self.frame = frame
        self.button_1 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_1.config(command= lambda :self.take_actions(self.button_1, 0))
        self.button_1.grid(row=1, column=0, sticky="nsew")

        self.button_2 = Button(frame,bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_2.config(command= lambda :self.take_actions(self.button_2, 1))
        self.button_2.grid(row=1, column=1, sticky="nsew")
        
        self.button_3 = Button(frame,bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_3.config(command= lambda :self.take_actions(self.button_3, 2))
        self.button_3.grid(row=1, column=2, sticky="nsew")

        self.button_4 = Button(frame,bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_4.config(command= lambda :self.take_actions(self.button_4, 3))
        self.button_4.grid(row=2, column=0, sticky="nsew")
        
        self.button_5 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_5.config(command= lambda :self.take_actions(self.button_5, 4))
        self.button_5.grid(row=2, column=1, sticky="nsew")
        
        self.button_6 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_6.config(command= lambda :self.take_actions(self.button_6, 5))
        self.button_6.grid(row=2, column=2, sticky="nsew")

        self.button_7 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_7.config(command= lambda :self.take_actions(self.button_7, 6))
        self.button_7.grid(row=3, column=0, sticky="nsew")

        self.button_8 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_8.config(command= lambda :self.take_actions(self.button_8, 7))
        self.button_8.grid(row=3, column=1, sticky="nsew")

        self.button_9 = Button(frame, bg="#000f6f",fg="#ffffff", font=("ALGERIAN", 14), width=8, height=4)
        self.button_9.config(command= lambda :self.take_actions(self.button_9, 8))
        self.button_9.grid(row=3, column=2, sticky="nsew")


        frame.grid()