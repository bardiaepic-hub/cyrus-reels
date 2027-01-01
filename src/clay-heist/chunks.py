# caption chunks: (text, words the word timer hears, gap after). A repeated text gets " #2" added to its key in timing.json.
S=[("Four experts.",2,.2),("One impossible job.",3,.2),("A table at Rosa's.",4,.5),
("Best lasagne in town.",4,.2),("Booked solid.",2,.15),("Forever.",1,.45),
("The only way in?",4,.2),("Ring Rosa.",2,.15),("During service.",2,.5),
("Frankie, the brains.",3,.2),("Shaz, the gadgets.",3,.35),
("Big Tony, the getaway scooter.",5,.25),("And Kevin.",2,.2),("Nobody knows why.",3,.6),
("Six o'clock.",2,.15),("Three phones.",2,.15),("Ring at once.",3,.4),
("Rosa's phone rang.",3,.15),("And rang.",2,.2),("Her hands?",2,.15),("Full of lasagne.",3,.55),
("Plan B.",2,.2),("Tony, through the kitchen.",4,.2),("Top speed, four miles an hour.",6,.45),
("Caught.",1,.2),("By Rosa's mum.",3,.15),("With a wooden spoon.",4,.6),
("So Rosa binned the phone.",5,.2),("New website.",2,.15),("Book button.",2,.5),
("Shaz checked.",2,.15),("Table for four.",3,.2),("One tap.",2,.15),("Booked.",1,.55),
("The greatest heist in history.",5,.25),("Through the front door.",4,.5),
("Kevin still doesn't know why he's here.",7,.6),
("Can customers book you without ringing?",6,.35),("Comment site,",2,.12),("and I'll DM you how to get started.",8,0)]
def keys():
    seen={}; out=[]
    for c,_,_ in S:
        seen[c]=seen.get(c,0)+1; out.append(c if seen[c]==1 else f"{c} #{seen[c]}")
    return out
