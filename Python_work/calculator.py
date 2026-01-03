def find_value_bets(probs, odds):
    outcomes = [f"Outcomes {i+1}" for i in range(len(probs))]
    
    data = []
    for outcome, p, o, in zip(outcomes, probs, odds):
        ev = (p * o) - 1
        data.append({
        "Outcome": outcome,
        "Your Probability": f"{p*100:.1f}%",
        "Fair Odds": round(1/p, 2),
        "Book Odds": o,
        "Expected Value": f"{ev*100:.2f}%",
        "Value Bet?": "Yes" if ev > 0 else "No"
        })

    return data
probs = [0.5, 0.3, 0.2]
odds = [2.2, 3.5, 6.0]

results = find_value_bets(probs, odds)

for r in results:
    print( f"{r['Outcome']:10} | " 
           f"Prob: {r['Your Probability']:>6} | "  
           f"Fair Odds: {r['Fair Odds']:>5} | " 
           f"Book Odds: {r['Book Odds']:>5} | "
           f"EV: {r['Expected Value' ]:>7} | "
           f"Value Bet?: {r['Value Bet?']}" 
        )
    
    
