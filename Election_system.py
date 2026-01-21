class Candidate:
    total_votes = 0
    
    def __init__(self , name):
        self.name = name
        self.my_vote = 0
        
    def vote_for_me(self):
        self.my_vote += 1
        Candidate.total_votes += 1
        
candidate1 = Candidate("Rahul")
candidate2 = Candidate("Modi")

candidate1.vote_for_me()
candidate1.vote_for_me()
candidate2.vote_for_me()
candidate2.vote_for_me()
candidate2.vote_for_me()

print(f"{candidate1.name} has {candidate1.my_vote} votes, {candidate2.name} has {candidate2.my_vote} votes, Totle votes are {Candidate.total_votes}")
