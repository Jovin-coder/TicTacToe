import tkinter as tk
from tkinter import Button,Frame,Label
import tic_tac_toe_actions as taui
# import tic_tac_toe_ui as tu
class OutroUi:
    def __init__(self):
        self.frame = None
        self.t_actions = taui.TicTacToeActions()
        # self.t_ui = tu.TicTacToeUi()

    
    def who_won(self, parent, result):
        self.score_board_label = Label(self.frame, bg="#05A000", fg="#000000", text="Winner Board", width=20, height=10)
        self.score_board_label.grid(row=0, column=0)
        self.total_score_label = Label(self.frame, text =result, bg="#00630d",fg="#000000")
        self.total_score_label.grid(row=1, column=1) 
        self.frame.grid(row=0, column=0)
        
        
        
    
    
        