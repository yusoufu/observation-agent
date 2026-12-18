# Template: Daily congestion and ancillary revenue notice, plus PMA and dispute log

*TEMPLATE for opportunity P21 (rank #3): Real-time settlement: congestion revenue, PMAs and ISO/counterparty disputes. Est. 1.7 h/month, $144/month at $85/h.*

# Part A. Daily congestion and ancillary revenue notice

**Owner:** the real-time shift lead who relieved congestion. **Send to:** Volume Management (DL-Portland Volume Mgmt) and the settlements analysts, copying Kate Symes. **When:** on the shift, as soon as the relief happens, so settlements can settle from it in the morning [3].

Source of truth is the inc sheet or CAPS. The inc sheet holds the correct pricing and schedule IDs [3], and the hours and volumes are entered there before you send [2]. Do not type figures from memory.

**Subject:** Congestion for [MM/DD/YY]

> Settlements,
>
> We relieved congestion on [date]. Hours and volumes are in the inc sheet; use the inc sheet or CAPS to settle in the morning.
>
> | Date | HE | MWs | Price | Counterparty / tie point | Desk in CAPS |
> |---|---|---|---|---|---|
> | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
>
> Hour-ahead congestion: allocated to ECTRT. Tie-point congestion: allocated to the desk entered in CAPS [4].
> Awarded wheels not in the inc sheet: [list, or "none"].
> Ancillary dispatch (spin or other, with times): [list, or "none"].
>
> Please confirm what you received in the flash. Differences go in the log below.

**Rules the notice enforces**

1. One row per hour. A missed hour is how settlements ends up short, for example HE 7 on a Saturday, 10 MWs at $99.00, missing from the flash [1].
2. Say plainly when revenue arrived for a day range, e.g. Sunday and Monday, so nobody has to infer it [11].
3. Any figure in an email to Real Time must match Enpower. Check the deal number and delivery point before sending [5].

# Part B. PMA and dispute log

Keep one shared sheet, one row per open item. Review it when the monthly prior-month-adjustment list arrives, not by email chain.

| # | Month | Item (book, charge, deal #) | Amount | Expected by Risk | Owner | Tape needed? (Y/N, who requested) | Status | Last chased |
|---|---|---|---|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

**How to use it**

- Enter every PMA line on arrival. The preliminary file can still change before month-end, and Risk asks you to confirm timing, for example taking a true-up at 10/31 or 11/30 [7].
- Check the month. In one case Risk had accounted for July variances but not August, leaving about $42,000 open [9]. A line for each month stops that gap being missed.
- Record annuities with deal numbers. They are scheduled to liquidate in the first hour of the first day of the month they reconcile [10].
- Disputes: put the tape request in the log on day one and who asked for it [6]. Dispute emails go to Bill Williams and Kate Symes, never to the customer [6].
- Anything still open at the next close keeps its row and gets an age. A $108,000 WBOM item sat as the only outstanding PMA after the rest of the sheet was resolved [8].

---

## Evidence

[1] `williams-w3/sent_items/302.`: "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
[2] `williams-w3/sent_items/300.`: "We relieved congestion this morning (08/16/01). The hours and volumes are in the inc sheet."
[3] `williams-w3/sent_items/96.`: "Please use the inc sheet or CAPS to settle in the morning. The inc sheet has correct pricing and schedule ID's."
[4] `williams-w3/sent_items/270.`: "All Congestion charges/revenue at tie points should still be allocated to the desk entered in CAPS."
[5] `williams-w3/sent_items/120.`: "it is imperative that any information included in an e-mail to Real Time corroborates with data entered into Enpower."
[6] `williams-w3/sent_items/131.`: "I need you to send emails regarding our disputes to myself and Kate Symes."
[7] `williams-w3/sent_items/135.`: "Please also confirm if you like to take the $108,388.02 at this month-end (10/31) or next month-end (11/30)."
[8] `williams-w3/sent_items/424.`: "I am still having a problem with the WBOM $108,000 as you are aware."
[9] `williams-w3/sent_items/266.`: "Risk has only accounted for July variances, not August"
[10] `williams-w3/sent_items/133.`: "All annuities are retroactively scheduled to liquidate on the first hour of the first day of the month they are intended to reconcile"
[11] `williams-w3/sent_items/311.`: "We recieved congestion relief revenue from the CAISO for Sunday and Monday, August 12th and 13th."
