from tkinter import Tk, Frame, Label, Button, Canvas, PhotoImage
from PIL import Image, ImageTk
import tic_tac_toe_ui as ttu

class IntroUI:
    def __init__(self):
      self.ttui= ttu.TicTacToeUi()
    
    
    def creat_ui (self):
        self.window = Tk()
        self.window.geometry("350x350")
        self.window.resizable(False, False)
        self.window.title("DENNY'S TIC TAC TOE")
        ti_tac_toe_image = PhotoImage(file="assets/P.png")
        self.frame =Frame(self.window)
        self.window.iconphoto(False, ti_tac_toe_image)

        self.frame.grid()


        self.add_components_to_ui(self.frame)
        self.window.mainloop()

    def show_next_ui(self):
        self.frame.grid_forget()
        children_list = self.frame.winfo_children()
        for children in children_list:
            children.destroy()
        self.ttui.append_buttons_to_ui(self.frame)
       

    def add_components_to_ui(self, frame):
        self.game_label = Label(frame, text="Tic Tac Toe",fg="#000000", font=("ALGERIAN", 20), width=10, height=5)
        self.game_label.grid(row=0, column=0, padx=85, sticky="nsew")

        self.play_button = Button(frame, text="<<>>PLAY",bg="#011fe0",fg="#000002", font=("Bauhaus 93", 20), width=10, height=5)
        self.play_button.config(command= lambda: self.show_next_ui() )
        self.play_button.grid(row=1, column=0, sticky="nsew")
        self.frame.grid(row=0, column=0)