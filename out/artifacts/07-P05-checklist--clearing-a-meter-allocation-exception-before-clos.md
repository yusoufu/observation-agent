# Checklist: Clearing a meter allocation exception before close

*CHECKLIST for opportunity P05 (rank #7): Meter allocation exceptions and accounting arrangements. Est. 1.3 h/month, $110/month at $85/h.*

# Checklist: Clearing a meter allocation exception before close

**Who uses it:** the volume management allocator holding the exception (UA4, feedback monitor or revenue volume comparison error).
**When:** the day the exception appears, and again in close week. Do not wait for month end.

## 1. Claim it (2 minutes)
- [ ] Write your name next to the meter and month in the shared exception list. Items stall when no one is named; one thread ended with "No one resolved this. It still needs to be done." [3]
- [ ] Name a backup before you go on vacation, so the item is not still open when you return. [3]

## 2. Gather the evidence first (10 minutes)
- [ ] Meter, production month, gas days, and the volume in question.
- [ ] Last deal number and its end date in Sitara; whether the deal is in POPS and MOPS.
- [ ] Is the meter outside measured? One meter was reported as "980070 DOES NOT EXISTS IN MIPS." [4] Ask measurement to confirm the flow before you ask anyone to extend a deal. [5]
- [ ] Is it a recurring arrangement? Some meters need an accounting arrangement every month, for example the storage deal that withholds 15% on injections. [6]

## 3. Choose one path and send one email
Send a single message to Daren Farmer (cc the scheduler and measurement), stating which you propose:
- [ ] **Extend or create the deal.** Give meter, days, volume, last deal number.
- [ ] **Move the volume.** Example: volume allocated to the Reliant 201 contract with no nomination had to be moved off before November close. [1]
- [ ] **Park on Strangers Gas** only as a stopgap, and say so in the email. Allocators have parked volume there "until I can get a contract from daren." [2]
- [ ] **Override the volume in POPS** with the daily activity from Gas Control when the feed shows zero or bad data. [8]
- [ ] **Escalate a bad feed.** A faulty SCADA feed can blow out the UA4 number, so call Gas Control the same day. [9]

## 4. Deadlines to watch
- [ ] Intercompany variances must be cleared by the end of the month. [10]
- [ ] Retro contract assignments received after the 10th workday take effect for the following month; volume management moves the earlier months. [11][12]
- [ ] Volume management wants allocation done on the day of the request, for example Bammel. [7]

## 5. Chase rule
- [ ] No answer in one business day: reply on the same thread, add the scheduler's name, and state the close date.
- [ ] No answer in two business days: ask the scheduler's manager to assign an owner. Do not re-send the same question.

## 6. Close the loop
- [ ] Record the outcome (deal number, override, or Strangers Gas) in the exception list.
- [ ] If the cause was a late or missing deal, tell the scheduler so the next month's deal is set up before flow.

## Known gap
Data-feed problems from measurement have been described as "a lack of accountability, no sense of urgency". [13] Bring any feed problem to the measurement meeting agenda instead of fixing it silently.

---

## Evidence

[1] `farmer-d/logistics/581.`: "A volume of 7247mm shows to have been allocated to the Reliant 201 contract"
[2] `farmer-d/logistics/581.`: "i have put this on strangas gas until I can get a contract from"
[3] `farmer-d/logistics/605.`: "No one resolved this. It still needs to be done."
[4] `farmer-d/logistics/1487.`: "980070 DOES NOT EXISTS IN MIPS."
[5] `farmer-d/logistics/1487.`: "I need to verify that flow occured so that I can have a deal(s)"
[6] `farmer-d/logistics/750.`: "It is used for the Texas General Land storage"
[7] `farmer-d/logistics/750.`: "wants to get Bammel allocated today."
[8] `farmer-d/logistics/1013.`: "activity you can obtain from Gas Control."
[9] `farmer-d/logistics/2051.`: "This issue will blow out our UA4 number,"
[10] `farmer-d/logistics/877.`: "We are required to clear intercompany"
[11] `farmer-d/logistics/1526.`: "receive an assignment from legal after the 10th workday, that assignment will"
[12] `farmer-d/logistics/1526.`: "leaving 4/00 - 11/00 to be moved by volume mangement."
[13] `farmer-d/logistics/1011.`: "a lack of accountability, no sense of urgency"
