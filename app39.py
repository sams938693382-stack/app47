class InstagramAccount:
    def __init__(self, username):
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self):
        self.following += 1

    def gain_follower(self):
        self.followers += 1

    def info(self):
        print(self.username, self.followers, self.following)


acc = InstagramAccount("coder_01")
acc.follow()
acc.gain_follower()
acc.info()