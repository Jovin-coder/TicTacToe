class TicTacToeActions:
    def __init__(self):
        self.next_value = "o"
        self.input_list =[]
        for var in range(0, 9):
            self.input_list.append("") 
        self.game_ended = False  
        

    def show_actions(self, btn_index):
        converted_position = int(btn_index)
        self.input_list[btn_index] = self.next_value

        if(self.input_list[0] == self.next_value and self.input_list[3] == self.next_value and self.input_list[6] == self.next_value):
            #print(f"Player {self.next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[0] == self.next_value and self.input_list[1] == self.next_value and self.input_list[2] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[3] == self.next_value and self.input_list[4] == self.next_value and self.input_list[5] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[6] == self.next_value and self.input_list[7] == self.next_value and self.input_list[8] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[2] == self.next_value and self.input_list[5] == self.next_value and self.input_list[8] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[1] == self.next_value and self.input_list[4] == self.next_value and self.input_list[7] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[0] == self.next_value and self.input_list[4] == self.next_value and self.input_list[8] == self.next_value):
            #print(f"Player {next_value} is the winner")
            self.game_ended = True

        elif(self.input_list[2] == self.next_value and self.input_list[4] == self.next_value and self.input_list[6] == self.next_value):
            
            self.game_ended = True

        # filtered_list =[var for var in self.input_list if var==""]
        filtered_list = []
        for var in self.input_list:
            if(var==""):
                filtered_list.append(var)
        if(len(filtered_list)== 0):
            return "THIS IS A THOUGH MATCH"
        




        
        if(self.next_value == "x"):
             self.next_value = "o"
        else:
            self.next_value = "x"

        # btn.config(text = self.next_value, state=tk.DISABLED)

        if(self.game_ended == True):
            return f"Player {self.next_value} is the winner"
        
        return self.next_value
        
    