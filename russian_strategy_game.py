import random

class Game:
    def __init__(self):
        self.resources = 100  # Starting resources
        self.turn = 0
        self.events = ["A trader offers you a deal.", "A wolf steals some resources.", "You find a hidden stash of resources!"]

    def display_status(self):
        print(f"Turn: {self.turn}")
        print(f"Resources: {self.resources}")

    def gather_resources(self):
        gathered = random.randint(10, 30)
        self.resources += gathered
        print(f"You gathered {gathered} resources!")

    def build(self):
        if self.resources >= 50:
            self.resources -= 50
            print("You built a new structure!")
        else:
            print("Not enough resources to build!")

    def trade(self):
        if self.resources >= 20:
            self.resources -= 20
            print("You traded for some useful items!")
        else:
            print("Not enough resources to trade!")

    def random_event(self):
        event = random.choice(self.events)
        print(event)

    def play_turn(self):
        self.turn += 1
        self.display_status()
        action = input("Choose an action - gather, build, trade or quit: ").lower()
        if action == "gather":
            self.gather_resources()
        elif action == "build":
            self.build()
        elif action == "trade":
            self.trade()
        elif action == "quit":
            print("Thanks for playing!")
            return False
        else:
            print("Invalid action. Try again.")
        self.random_event()
        return True

    def run(self):
        while self.play_turn():
            continue

if __name__ == "__main__":
    game = Game()
    game.run()