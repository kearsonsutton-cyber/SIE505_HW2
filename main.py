# (rider_id, membership)
riders = [
    ("R1", "Member"),
    ("R2", "Casual"),
    ("R3", "Member"),
    ("R4", "Casual"),
    ("R5", "Member"),
    ("R6", "Member"),
    ("R7", "Casual")
]

# I find it easiest to make classes first, so skip over this if this wasn't necessary
class Rider():
    def __init__(self, id, status):
        self.id = id
        self.status = status


def main():
    print('(SIE 505 HW 2) Program Runs')

if __name__ == '__main__':
    main()