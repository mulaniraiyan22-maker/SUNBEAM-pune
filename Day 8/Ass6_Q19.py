#Q19.Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.

class Player:
    def __init__(self, name, no):
        self._name = name
        self._no = no

    def print_details(self):
        print(f"Player Name : {self._name}")
        print(f"Jersey No : {self._no}")


class Team:
    def __init__(self, player0, player1, player2):
        self._player0 = player0
        self._player1 = player1
        self._player2 = player2

    def display_details(self):
        self._player0.print_details()
        self._player1.print_details()
        self._player2.print_details()


p1 = Player("AAA", 7)
p2 = Player("BBB", 18)
p3 = Player("CCC", 45)

t1 = Team(p1, p2, p3)
t1.display_details()
