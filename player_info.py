import random


class Player:
    def __init__(self, name, is_bot):
        
        self.name = name
        self.is_bot = is_bot
        self.total_score = 0
        self.turn_score = 0
        
    def display_info(self):
        return f"user :{self.name}, \nbot: {self.is_bot}, \ntotal: {self.total_score}, \nturn: {self.turn_score}"

    def change_total_score(self):
        self.total_score += self.turn_score
        self.turn_score = 0

    def add_rolled_dice(self, dice_rolled):
            self.turn_score += dice_rolled

    def choose_action(self, highest):
        if self.is_bot:
            if highest > self.total_score:
                if self.turn_score < 35:
                    return "R"
                else:
                    return "H"
                
            
            elif self.turn_score < 25:
                return "R"
            else:
                return "H"
            
        else:
            your_call = input("press R to roll or H to hold: ").upper()
            return your_call



class Game:
    def __init__(self, players, winning_score):
        self.players = players
        self.winning_score = winning_score
    def dice_roll(self):
        dice = random.randint(1 ,6)
        return dice
    
    def players_turn(self, player):
        print("===========================")
        print(f"{player.name}'s turn")
        print("==========================")
        while True:
            your_call = player.choose_action(self.highest_score())
            if your_call == "R":
                result = self.dice_roll()
                print(f"{player.name} rolled {result}")
                
                if result == 1:
                    player.turn_score = 0 
                    print("Turn score lost")
                    break
                else:
                    player.add_rolled_dice(result)
                    print(f"Turn score: {player.turn_score}")
            elif your_call == "H":
                print("your turn ends")
                player.change_total_score()
                break
            else:
                print("invalid input ")

    def highest_score(self):
        highest = 0
        for player in self.players:
           if player.total_score > highest:
            highest = player.total_score 
        return highest

    def check_winner(self, player):
        # self.winning_score = 50
        if player.total_score >= self.winning_score:
            print(f"{player.name}, wins with {player.total_score} point")
            # self.display_scoreboard()
            return True
        return False

    def play(self):
        
        while True:
            for player in self.players:
                self.players_turn(player)
                winner = self.check_winner(player)
                self.display_scoreboard()
                if winner:
                    return  
                


    def display_scoreboard(self):
        print("===========================")
        print("SCOREBOARD") 
        print("===========================") 
        for player in self.players:
            # if self.check_winner:
            print(f"{player.name}      Total: {player.total_score}     Turn: {player.turn_score}") 
        print("===========================") 


def game_settings():
    while True:
        try:
            how_many_player = int(input("how many player do you want from 2 to 4: "))
            if how_many_player < 2 or how_many_player > 4:
                print("invalid input try again")
                continue
            break

        except ValueError:
            print("sorry input a valid number")  
        # print("welcome")
            continue
                    
    players = []
    for i in range(how_many_player):
        name = input("input your name: ")
        while True:
            bot_verification = input("are you a bot y / n: ").lower()
            if bot_verification not in ("y", "n"):
                print("invalid input")
                continue
            else:
                break
        if bot_verification == "y":
            is_bot = True
        else:
            is_bot = False
        player = Player(name, is_bot=is_bot) 
        players.append(player)

    while True:
        try:
            winning_score = int(input("what do you want your winning score to be: "))
            
            if winning_score <= 0:
                print("invalid input try again")
                continue
            else:
                break
        except ValueError:
            print("not allowed, input correct value")
            continue
    return players, winning_score

players, winning_score = game_settings()
game = Game(players, winning_score)

game.play()


