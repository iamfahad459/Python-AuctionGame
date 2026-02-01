def highest_bidder(bidding_dict):
    winner= ""
    highest_bid=0
    for bidder in bidding_dict:
        if bidding_dict[bidder]>highest_bid:
            highest_bid=bidding_dict[bidder]
            winner= bidder
            
    price(f"The winner is {winner} with a bid of {highest_bid}")        
    

bids={}
continue_bidding=True

while continue_bidding:
    name=input("What is your name: ")
    price=int(input("What is your bid: "))
    bids[name]=price
    should_continue=input("Are there any more bidders? 'yes' or 'no'\n").lower()
    if should_continue=="no":
        continue_bidding=False
        highest_bidder(bids)



