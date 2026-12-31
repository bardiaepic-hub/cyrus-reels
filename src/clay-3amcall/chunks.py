# caption chunks: (text, words the word timer hears, gap after). A repeated text gets " #2" added to its key in timing.json.
S=[("Three in the morning.",4,.2),("Clive's customers vanish.",3,.2),("Without a trace.",3,.55),
("Clive.",1,.15),("Locksmith.",1,.2),("Never met a lock he couldn't open.",7,.5),
("At night, his phone never rings.",6,.25),("So where did they go?",5,.55),
("Exhibit A.",2,.2),("Derek.",1,.15),("Locked out.",2,.15),("In his dressing gown.",4,.45),
("Clive's number?",2,.2),("On Derek's fridge.",3,.15),("Inside.",1,.55),
("So Derek searched.",3,.2),("Locksmith near me.",3,.3),
("Top result.",2,.15),("Forty minutes away.",3,.45),
("Derek waited.",2,.15),("In the rain.",3,.15),("Two hours.",2,.45),
("Clive was round the corner.",5,.2),("Asleep.",1,.6),
("The suspect was never a person.",6,.25),("It was an ad.",4,.65),
("So Clive did the unthinkable.",5,.25),("He got his own.",4,.5),
("Next night.",2,.15),("Derek.",1,.15),("Locked out.",2,.15),("Again.",1,.4),
("Locksmith near me.",3,.2),("Top result.",2,.15),("Clive.",1,.4),
("Four minutes.",2,.15),("Door open.",2,.15),("Case closed.",2,.55),
("Clive's number?",2,.15),("Still on the fridge.",4,.15),("Inside.",1,.6),
("Can they find you at night?",6,.3),("Comment ads,",2,.12),("and I'll DM you how to get started.",8,0)]
def keys():
    seen={}; out=[]
    for c,_,_ in S:
        seen[c]=seen.get(c,0)+1; out.append(c if seen[c]==1 else f"{c} #{seen[c]}")
    return out
