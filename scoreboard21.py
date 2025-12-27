from turtle import Turtle
ALIGNMENT = 'center'
FONT = ("Arial", 24 , "normal")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open('snake_high_score.txt')as file: #isse jo my_file.txt hai wo  open hoga
            # self.contents = file.read().strip() #isse wo file ka sara content return hoga
            # self.last_digit = int(self.contents[-1])
            self.contents = int(file.read())

        
        self.high_score = self.contents
        self.color('white')
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align = ALIGNMENT, font = FONT)


    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open('snake_high_score.txt', mode = 'w') as file: #by mode a you can write text in existing file by deleting previous data
                file.write(str(self.high_score))
            
        self.score = 0
        self.update_scoreboard()




    # def game_over(self):
    #     self.goto(0,0)
    #     self.write(f"GAME OVER:" , align = ALIGNMENT, font = FONT)

    def increase_score(self):
        self.score +=1
        
        self.update_scoreboard()