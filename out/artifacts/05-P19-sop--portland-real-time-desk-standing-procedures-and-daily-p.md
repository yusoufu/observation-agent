# SOP: Portland real-time desk standing procedures and daily position handoff

*SOP for opportunity P19 (rank #5): Real-time power position notices and shift instructions. Est. 1.4 h/month, $121/month at $85/h.*

# SOP: Portland real-time desk standing procedures and daily position handoff

**Owner:** Bill Williams III (real-time desk manager). **Maintainer:** Kate Symes, who already offered to compile the cuts reference manual [11]. **Audience:** the real-time shift. **Rule:** a new instruction is added here first, then the email only says "SOP section X changed".

## 1. Daily position handoff (replaces free-text position emails)

Send one line per book and hub in this format, then act on it:

`Book | Hub | Long/Short | MWs | Hours (HE x-y) | Price | Day | Deal # or index`

The desk already writes positions this way in prose, for example "We are long 25 mws in NP-15 at $54 for HE 7-22" [16]. Deals go under the book named in the handoff, such as ST-WBOM [17]. Always state the time zone (Pacific) and the Enpower deal number if one exists.

## 2. Fixed cut-offs and recurring duties

| When | Duty | Source |
|---|---|---|
| By 3:00 AM nightly | Create customer finals in CAPS or FSP. Volume management runs its job at 3:00; if finals are missing it reruns at 5:00 AM, so late finals mean stale estimates | [1][2] |
| Top of EVERY hour | Call Grays Harbor and Frontier, then call BPA with the ACTUAL generation, then sign off the hour in the services book | [3][4] |
| If the hourly call takes over 5 minutes | Tell the desk manager | [5] |
| Every deal ticket and schedule change | Put the Tag # in the inc sheet | [15] |

## 3. Colstrip cut procedure (current version)

Trigger: Colstrip goes down, which leaves the desk short at the Montana system and long at the PGE system [6].

1. Start with the physical cut sheet, kept in the drawer above the SAR's [7].
2. In Enpower build the index forward buy from PGE under STNW for the total MWs cut, and enter the BPA transmission deal (MIDC to MPC SYS).
3. Query the counterparty deals in deal scheduling, zero out the buy from PGE at MPC SYS, then link the deals.
4. Check the real-time position manager and confirm the desk is flat [8].
5. Record the cuts in the Lotus Notes Cuts Database, the slowest step, so start it early [9].
6. Add notes in the Discussion Forum and email the groups, Kate Symes and Bill.

Procedure changes are posted as a dated revision at the top of this section, not as a new forward.

## 4. Standing entry rules

- Swaps: use the swap function in Enpower; no more annuities for financial deals [13].
- All El Paso Electric deals, and related deals with an EPEC group in Enpower, are entered and scheduled in MST [10].
- Enpower and CAPS entry follows the attached standard that covers 99% of cases; exceptions go to Bill [12].
- Do not sell below $15 for El Paso without ramping down Four Corners [14].

## 5. Maintaining this SOP

- Every Friday the maintainer moves any new rule from the week's emails into the right section, with the date.
- New joiners read sections 2 to 4 before their first shift.
- Open items, such as the FERC clarification or CAISO notices, stay in the manager's email until they become standing rules.

---

## Evidence

[1] `williams-w3/sent_items/413.`: "Volume management needs us to create customer finals by 3AM each night in CAPS or FSP."
[2] `williams-w3/sent_items/413.`: "If the Customer Finals are not created by 3:00, then our job will be run again at 5:00am."
[3] `williams-w3/sent_items/357.`: "We must call Grays Harbor and Frontier at the top of EVERY hour."
[4] `williams-w3/sent_items/357.`: "Finally, sign off the hour in the services book."
[5] `williams-w3/sent_items/357.`: "If this process takes more than 5 minutes, please let me know."
[6] `williams-w3/sent_items/336.`: "When Colstrip goes down we will be short at Montana system and long at PGE System."
[7] `williams-w3/sent_items/336.`: "Be sure to begin with a physical cut sheet (in drawer above SAR's)."
[8] `williams-w3/sent_items/336.`: "Check real time postion manager, make sure you are flat."
[9] `williams-w3/sent_items/336.`: "Make cuts in Lotus Notes Cuts Database (this is the most time consuming portion of this procedure)."
[10] `williams-w3/sent_items/137.`: "All El Paso Electric Deals and related deals for El Paso Electric (ie buying from SRP selling to EPE--anything with a group of EPEC in Enpower) need to be in MST."
[11] `williams-w3/sent_items/384.`: "I don't want to forget to start compiling a reference manual for handling cuts."
[12] `williams-w3/sent_items/239.`: "It details how we will be entering our Enpower and CAPS 99% of the time."
[13] `williams-w3/sent_items/432.`: "When doing swaps please use the swap function in Enpower. Do not enter annuities anymore for financial deals."
[14] `williams-w3/sent_items/298.`: "DO NOT SELL BELOW $15 FOR EL PASO WITHOUT RAMPING DOWN FOUR CORNERS!"
[15] `williams-w3/sent_items/244.`: "Please remember to put the Tag # in the inc sheet."
[16] `williams-w3/sent_items/512.`: "We are long 25 mws in NP-15 at $54 for HE 7-22."
[17] `williams-w3/sent_items/502.`: "Please make deals under ST-WBOM."
