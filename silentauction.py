def bidding(bidders):
    name = input("What is your name?: ")
    bid = input("What is your bid?: $")
    if bid.isnumeric():
        bidders[name] = bid
    else:
        print("invalid details")
        bidding(bidders)
    return bidders


def find_winner(bid_dict):
    winner = 0
    winner_name = 0
    for name in bid_dict:
        bid_amount = int(bid_dict[name])
        if bid_amount > winner:
            winner = bid_amount
            winner_name = name
        else:
            pass
    print("\n" * 100)
    print(f"The winner is {winner_name} with a bid of ${winner}")

bids = {}

print("Welcome to the silent auction program.")
auction = True
while auction is True:
    bidding_dict = bidding(bids)
    next = input("Are there any other bidders? Type 'Y' or 'N'").lower()
    if next == 'Y' or next == 'y':
        print("\n"*100)
        auction = True
    elif next == 'N' or next == 'n':
        auction = False
        find_winner(bidding_dict)
    else:
        print("Invalid input")



