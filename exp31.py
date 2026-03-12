from collections import defaultdict, deque


class SocialNetwork:

    def __init__(self):
        self.graph = defaultdict(set)

    # Add new user
    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()
            print(user, "added to network")
        else:
            print("User already exists")

    # Add friendship
    def add_friendship(self, user1, user2):

        if user1 not in self.graph or user2 not in self.graph:
            print("Both users must exist")
            return

        self.graph[user1].add(user2)
        self.graph[user2].add(user1)

        print("Friendship added between", user1, "and", user2)

    # Show friends
    def show_friends(self, user):

        if user not in self.graph:
            print("User not found")
            return

        print("Friends of", user, ":", self.graph[user])

    # Mutual friends
    def mutual_friends(self, user1, user2):

        if user1 not in self.graph or user2 not in self.graph:
            print("User not found")
            return

        mutual = self.graph[user1].intersection(self.graph[user2])

        print("Mutual friends:", mutual)

    # Shortest connection path
    def shortest_path(self, start, end):

        visited = set()
        queue = deque([(start, [start])])

        while queue:

            current, path = queue.popleft()

            if current == end:
                print("Shortest connection path:", " -> ".join(path))
                return

            visited.add(current)

            for friend in self.graph[current]:

                if friend not in visited:
                    queue.append((friend, path + [friend]))

        print("No connection found")

    # Friend recommendation
    def recommend_friends(self, user):

        if user not in self.graph:
            print("User not found")
            return

        recommendations = set()

        for friend in self.graph[user]:

            for fof in self.graph[friend]:

                if fof != user and fof not in self.graph[user]:
                    recommendations.add(fof)

        print("Recommended friends:", recommendations)


# ----------- MENU PROGRAM -----------

network = SocialNetwork()

while True:

    print("\n1 Add User")
    print("2 Add Friendship")
    print("3 Show Friends")
    print("4 Mutual Friends")
    print("5 Shortest Connection Path")
    print("6 Friend Recommendation")
    print("7 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        user = input("Enter user name: ")
        network.add_user(user)

    elif choice == "2":
        u1 = input("User1: ")
        u2 = input("User2: ")
        network.add_friendship(u1, u2)

    elif choice == "3":
        user = input("Enter user: ")
        network.show_friends(user)

    elif choice == "4":
        u1 = input("User1: ")
        u2 = input("User2: ")
        network.mutual_friends(u1, u2)

    elif choice == "5":
        u1 = input("Start user: ")
        u2 = input("End user: ")
        network.shortest_path(u1, u2)

    elif choice == "6":
        user = input("Enter user: ")
        network.recommend_friends(user)

    elif choice == "7":
        break