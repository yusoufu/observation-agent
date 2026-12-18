# Where the company loses time

Generated 2026-12-18 19:29. Every figure below traces to quoted messages; the dashboard (`python3 -m obs serve`) lets you click through to each one.

**24 recurring processes, 24.0 hours/month of automatable work, $2,036/month at $85/hour.** Adjusted for files missing from the archive: $3,365/month.

Coverage: 3240 files read, 46 duplicates folded into their originals, 3194 distinct messages analysed, 3 with unusable dates (kept, but excluded from frequency maths).

## Ranked opportunities

| # | Process | Instances | Per month | Min each | Automatable | Hours/mo | $/mo | Adjusted $/mo |
|---|---|---|---|---|---|---|---|---|
| 1 | Weekly California capacity and price report | 20 | 6.28 | 45 | 75% | 3.5 | $300 | $310 |
| 2 | Meter flow without a valid Sitara deal: extend, create or write off | 172 | 11.21 | 30 | 50% | 2.8 | $238 | $642 |
| 3 | Real-time settlement: congestion revenue, PMAs and ISO/counterparty disputes | 41 | 7.52 | 45 | 30% | 1.7 | $144 | $151 |
| 4 | Real-time Enpower/CAPS deal entry and schedule reconciliation | 65 | 8.38 | 30 | 40% | 1.7 | $143 | $145 |
| 5 | Real-time power position notices and shift instructions | 87 | 11.42 | 15 | 50% | 1.4 | $121 | $123 |
| 6 | Transwestern capacity contracts, amendments and postings | 45 | 9.13 | 20 | 45% | 1.4 | $116 | $132 |
| 7 | Meter allocation exceptions and accounting arrangements | 67 | 4.84 | 40 | 40% | 1.3 | $110 | $290 |
| 8 | Daily and monthly customer and producer nomination intake | 131 | 5.64 | 20 | 60% | 1.1 | $96 | $255 |
| 9 | Monthly hours, activity driver, cost allocation and budget surveys | 73 | 3.33 | 30 | 60% | 1.0 | $85 | $204 |
| 10 | Auditor information requests (Arthur Andersen) | 16 | 3.27 | 60 | 30% | 1.0 | $83 | $84 |
| 11 | Sitara deal ticket corrections and rebooks requested by settlements | 132 | 5.76 | 25 | 40% | 1.0 | $82 | $190 |
| 12 | Book flips and bankruptcy book deal moves | 61 | 3.94 | 25 | 55% | 0.9 | $77 | $91 |
| 13 | Pipeline imbalance and scheduled-versus-actual volume reconciliation | 67 | 2.55 | 60 | 35% | 0.9 | $76 | $173 |
| 14 | Daily P&L, book officialization and month-end flash support | 77 | 3.35 | 45 | 35% | 0.9 | $75 | $86 |
| 15 | Trading book, curve, mapping and reference data setup | 56 | 2.8 | 30 | 45% | 0.6 | $54 | $59 |
| 16 | Counterparty invoice, price and payment disputes | 79 | 3.45 | 40 | 25% | 0.6 | $49 | $122 |
| 17 | System access, IDs and environment migration requests | 57 | 3.3 | 20 | 50% | 0.6 | $47 | $55 |
| 18 | HR admin: reviews, recruiting, time reports, expenses and meeting scheduling | 74 | 3.3 | 15 | 50% | 0.4 | $35 | $45 |
| 19 | Daily report forwarding and distribution list upkeep | 109 | 4.26 | 5 | 90% | 0.3 | $27 | $35 |
| 20 | Meter shut-in, pipeline outage and weekend on-call notices | 44 | 2.03 | 15 | 50% | 0.3 | $22 | $58 |
| 21 | Desk coverage and responsibility handoffs | 37 | 1.45 | 15 | 60% | 0.2 | $18 | $32 |
| 22 | EOL to Sitara/Tagg bridge errors and deal linking | 22 | 0.98 | 25 | 50% | 0.2 | $17 | $27 |
| 23 | Pipeline pathing and unclear scheduling ownership | 21 | 0.9 | 30 | 30% | 0.1 | $12 | $31 |
| 24 | Gas logistics month-end close and bridge back | 7 | 0.29 | 45 | 50% | 0.1 | $9 | $25 |

How a row is computed (code, not a model): instances = days of activity on threads the evidence cites, counting every archived message in those threads, each thread owned by one process; per month = instances / months between first and last instance (floor 1); hours = per month x minutes each x automatable share / 60; dollars = hours x rate. Minutes and share are the model's estimates and are shown with their reasoning. Adjusted = each instance weighted by 1 / share of its folder the archive kept (file numbering gaps).

## 1. Weekly California capacity and price report  ($300/month)

Every Thursday or Friday Michelle Lokay compiles Transwestern and El Paso deliveries to California, San Juan lateral throughput and Gas Daily prices into the same report and emails it to the commercial group.

- Seen as 20 instances in 19 threads, 2001-12-14 to 2002-03-22 (6.28/month)
- Who: michelle.lokay@enron.com (36), audrey.robertson@enron.com (17), steven.harris@enron.com (16), kimberly.watson@enron.com (16), lorraine.lindberg@enron.com (16)
- Where it stalls: Figures are retyped every week, so wrong dates need correction resends and capacity system delays hold up the report. (1 threads with a gap over 48 h)
- Estimate: 45 min each, 75% automatable. Pulling deliveries and prices and writing the same narrative takes about 45 minutes a week. The inputs are system data and published prices, so a generated report leaves only a short commentary.
- Opportunity: Auto-generated weekly California capacity report: Pull weekly delivery volumes, utilization and Gas Daily prices into a fixed report layout automatically. The marketer adds a line of commentary and sends it.

Evidence:
- `lokay-m/sent_items/18.` (occurrence): "Subject: California Capacity Report for Week of 12/10-12/14"
- `lokay-m/sent_items/67.` (occurrence): "Subject: California Capacity Report for Week of 12/17-12/21"
- `lokay-m/sent_items/63.` (occurrence): "Subject: California Capacity Report for Week of 12/26-12/28"
- `lokay-m/sent_items/55.` (occurrence): "Subject: California Capacity Report for Week of 12/31-01/04"
- `lokay-m/sent_items/47.` (rework): "Subject: FW: California Capacity Report for Week of 12/31-01/04"
- `lokay-m/sent_items/46.` (rework): "Sorry, the effective date for this new report is 01/07-01/11."
- ... 15 more in data.json

## 2. Meter flow without a valid Sitara deal: extend, create or write off  ($238/month)

After measurement closes, volume management, settlements and logistics analysts find gas that flowed at a meter on days with no deal or an expired deal. They email Daren Farmer one meter at a time asking him to extend, roll or create a Sitara ticket, or to sign a write-off of the volume to unaccounted-for gas from HPL Strangers Gas. This happens every month for years.

- Seen as 172 instances in 144 threads, 1999-12-15 to 2001-03-26 (11.21/month)
- Who: daren.farmer@enron.com (177), aimee.lannou@enron.com (51), jackie.young@enron.com (34), clem.cernosek@enron.com (31), mary.poorman@enron.com (27)
- Where it stalls: Every case waits on one approver's answer, so the same meters are re-asked weeks later and chased with reminders while allocation exceptions stay open. (13 threads with a gap over 48 h)
- Estimate: 30 min each, 50% automatable. Each thread restates the meter, month, last deal number and volume, then follows up and confirms entry, which adds up to about half an hour across analyst and approver. A generated exception list with one-click extend/write-off approval would remove the restating and chasing, but the decision itself stays with the trader.
- Opportunity: Monthly no-deal flow exception queue with one-click approval: Generate the list of meters with flow and no active deal straight from the allocation/UA4 report, pre-filled with the last deal, term and volume. The deal owner picks extend, new deal or write-off in a single batch instead of answering one email per meter.

Evidence:
- `farmer-d/logistics/590.` (request): "Sitara Deal 92943 for meter 1431 has expired on Oct 31, 1999"
- `farmer-d/logistics/591.` (handoff): "Could you please resolve this issue for Howard?"
- `farmer-d/logistics/596.` (request): "deal 96731 is not in CPR for 6/98 or OSS."
- `farmer-d/logistics/1224.` (request): "I checked the deal ticket (286824) and it ends on 6/17."
- `farmer-d/logistics/638.` (request): "Please establish a spot ticket for United Oil & Minerals, Inc. at meter 5053"
- `farmer-d/logistics/647.` (request): "Please create a Sitara record for this production at your"
- ... 176 more in data.json

## 3. Real-time settlement: congestion revenue, PMAs and ISO/counterparty disputes  ($144/month)

The real-time desk reports congestion relief revenue and ancillary dispatch to settlements, reviews prior month adjustments and annuity true-ups, reconciles ISO awards and transmission charges, and resolves counterparty disputes by pulling call tapes.

- Seen as 41 instances in 37 threads, 2001-07-03 to 2001-12-17 (7.52/month)
- Who: bill.williams@enron.com (48), kate.symes@enron.com (13), jim.reyes@enron.com (12), virginia.thompson@enron.com (11), mark.guzman@enron.com (7)
- Where it stalls: PMA items and disputes stay open for weeks because the information sent to real time doesn't match Enpower and settlements gets partial figures. (2 threads with a gap over 48 h)
- Estimate: 45 min each, 30% automatable. Tracing a PMA charge or dispute through Enpower, the inc sheet and tapes takes about 45 minutes per thread. A standard congestion revenue report helps, but dispute resolution is negotiation and judgement.
- Opportunity: Standard congestion and ancillary revenue report to settlements: Generate the next-morning congestion and ancillary revenue figures from CAPS and the service sheet in a fixed format for settlements. Keep a dispute log with tape references so PMA reviews start from known items.

Evidence:
- `williams-w3/sent_items/442.` (request): "Why does a change in counterparty result in a loss of revenue?"
- `williams-w3/sent_items/435.` (rework): "then we should also have received a credit for no longer buying from MPC"
- `williams-w3/sent_items/441.` (request): "Why would we receive a charge for a reduction in purchased energy"
- `williams-w3/sent_items/424.` (stall): "I am still having a problem with the WBOM $108,000 as you are aware."
- `williams-w3/sent_items/419.` (handoff): "I am following up with Settlements group in Houston regarding the other side of the deal"
- `williams-w3/sent_items/426.` (reminder): "Any word on the BOM PMA?"
- ... 45 more in data.json

## 4. Real-time Enpower/CAPS deal entry and schedule reconciliation  ($143/month)

Real-time traders build deals in Enpower and schedules in CAPS, create DA/HA finals, check out schedules nightly with counterparties, and reconcile EPE schedule sheets, SAR and position managers. Duplicates, wrong books and missing schedules are fixed by email.

- Seen as 65 instances in 63 threads, 2001-06-11 to 2002-02-03 (8.38/month)
- Who: bill.williams@enron.com (70), john.anderson@enron.com (17), craig.dean@enron.com (17), kate.symes@enron.com (17), mark.guzman@enron.com (16)
- Where it stalls: Entry mistakes and scrape or SQL failures are found after the fact, and schedules are repeatedly left off the EPE sheet, so reconciliations are redone by hand. (2 threads with a gap over 48 h)
- Estimate: 30 min each, 40% automatable. Each correction or reconciliation compares Enpower, CAPS and sheets and emails fixes, about 30 minutes. An automated Enpower-to-CAPS tie-out would catch most mismatches, but fixing them needs trader knowledge.
- Opportunity: Automated Enpower vs CAPS nightly tie-out: Compare Enpower deals, CAPS schedules and the EPE sheet each night and list mismatches by book and hour for the shift. A consolidated position view replaces running the stand-alone reports by hand.

Evidence:
- `williams-w3/sent_items/510.` (rework): "CAPS shows a final of 25 mws as a firm import.  This should be a n-firm export."
- `williams-w3/sent_items/501.` (rework): "Unfortunately the change to $290 was not the final price for deal #620476 on 05/23."
- `williams-w3/sent_items/514.` (request): "Could you send me and Donna Shediun an e-mail, documenting the Decline to Harbor and Martel"
- `williams-w3/sent_items/499.` (request): "Please tell me who this CP is?"
- `williams-w3/sent_items/473.` (occurrence): "CAPS will be down from HE 20 through HE 1 on Saturday morning."
- `williams-w3/sent_items/453.` (rework): "We had some double deal-entry last night under the ST-WBOM book."
- ... 75 more in data.json

## 5. Real-time power position notices and shift instructions  ($121/month)

The Portland real-time desk manager emails the shift each day with long and short positions by book and hub, lending deals, generation-cut and hourly checkout procedures, scheduling rules and relayed CAISO, BPA and counterparty notices.

- Seen as 87 instances in 81 threads, 2001-06-12 to 2002-01-31 (11.42/month)
- Who: bill.williams@enron.com (84), craig.dean@enron.com (53), mark.guzman@enron.com (53), eric.linder@enron.com (53), bert.meyers@enron.com (53)
- Where it stalls: Instructions are piecemeal and repeated after mistakes, and the same rules and notices are re-sent because there is no standing reference. (4 threads with a gap over 48 h)
- Estimate: 15 min each, 50% automatable. Each notice takes about 15 minutes to write and act on, plus follow-up corrections. A structured position handoff sheet and a maintained procedures manual would remove much of the rewriting, while the trading calls stay with people.
- Opportunity: Real-time desk procedures manual and position handoff sheet: Collect the standing rules (deal entry, cuts, checkouts, tags, El Paso limits) in one versioned manual. Replace free-text position emails with a structured daily handoff sheet by book, hub, hours and price.

Evidence:
- `williams-w3/sent_items/512.` (occurrence): "We are long 25 mws in NP-15 at $54 for HE 7-22."
- `williams-w3/sent_items/506.` (occurrence): "Going forward, please put all the ST-CALI sales or length in the service sheet beneath our activity."
- `williams-w3/sent_items/502.` (occurrence): "Please make deals under ST-WBOM."
- `williams-w3/sent_items/496.` (occurrence): "We are long 25 mws 7-22 on Monday in SP-15 at $65.  Deals should be under ST-WBOM."
- `williams-w3/sent_items/487.` (reminder): "These schedule changes must be called in.  Just a reminder."
- `williams-w3/sent_items/466.` (request): "We are long 25 mws on peak for 06/27/01 in SP-15."
- ... 85 more in data.json

## 6. Transwestern capacity contracts, amendments and postings  ($116/month)

Transwestern marketing approves shipper capacity and contract change requests and forwards them to contract administration, tracks credit approvals and the contract status list, posts available capacity and rate matrices, and debates manual invoice adjustments and expansion cost estimates.

- Seen as 45 instances in 38 threads, 2001-10-26 to 2002-03-25 (9.13/month)
- Who: michelle.lokay@enron.com (51), dennis.lee@enron.com (15), tk.lohman@enron.com (10), mark.mcconnell@enron.com (10), kimberly.watson@enron.com (8)
- Where it stalls: Each approval is a manual forward with retyped details, contracts wait on CAFs or counterparty requests, and capacity postings go up late. (3 threads with a gap over 48 h)
- Estimate: 20 min each, 45% automatable. Each request is read, approved, retyped to contract admin and confirmed, about 20 minutes. An intake form feeding contract admin directly, plus templated posting reminders, removes the retyping, and commercial approval stays manual.
- Opportunity: Capacity request intake routed to contract administration: Capture shipper capacity and amendment requests in a form that, once approved, creates the contract admin task with all details. Send bid-deadline reminders to shippers from a template list instead of one by one.

Evidence:
- `lokay-m/inbox/8.` (occurrence): "Please post the attached TW rate matrix, MATRIX200111.doc, effective 11/1/2001."
- `lokay-m/inbox/7.` (rework): "Here is another matrix of TW "Current Shipper" rates & surcharges."
- `lokay-m/inbox/10.` (occurrence): "California Capacity Report for Week of 10/22-10/26"
- `lokay-m/inbox/5.` (handoff): "Attached are the Burlington FT contracts that have used alternate points from October,. 2000 through September, 2001."
- `lokay-m/inbox/3.` (rework): "Here's another file that includes April through September."
- `lokay-m/inbox/44.` (handoff): "Would you have time to handle this I/C?  If so, please let Perry know that you are the marketing contact."
- ... 49 more in data.json

## 7. Meter allocation exceptions and accounting arrangements  ($110/month)

Volume management and allocators clear meters on UA4, feedback-monitor and revenue volume comparison error reports by zeroing, reallocating or overriding volumes, creating accounting arrangements, and coordinating multi-step meter replacements and allocation rule changes. They ask schedulers, measurement and Daren Farmer which contract or days apply.

- Seen as 67 instances in 51 threads, 1999-12-14 to 2001-02-07 (4.84/month)
- Who: daren.farmer@enron.com (72), pat.clynes@enron.com (26), howard.camp@enron.com (22), jackie.young@enron.com (19), rita.wynne@enron.com (15)
- Where it stalls: Items bounce between allocators, schedulers and measurement with no clear owner, so the same exceptions are re-researched and chased before each close. (8 threads with a gap over 48 h)
- Estimate: 40 min each, 40% automatable. Each exception means comparing POPS, Sitara and MOPS, emailing several people and redoing the allocation, roughly 40 minutes. An exception report that pre-matches deals, track IDs and paths would remove much of the lookup, but deciding which contract applies stays manual.
- Opportunity: Pre-matched allocation exception report with owner assignment: Join the UA4 and feedback error reports to Sitara deals, paths and track IDs so each exception arrives with its likely cause and an assigned owner. Standing accounting arrangements for recurring storage and withdrawal volumes replace the monthly workaround.

Evidence:
- `farmer-d/logistics/595.` (request): "Daren - I need your help in resolving this issue."
- `farmer-d/logistics/617.` (reminder): "I need some information for Daren before it"
- `farmer-d/logistics/621.` (request): "Daren is there a deal in CPR which may not have fed over to OSS?"
- `farmer-d/logistics/622.` (rework): "Revision - According to measurement, there is flow of 7,394 in 8/98"
- `farmer-d/logistics/670.` (stall): "So, is this ok now?"
- `farmer-d/logistics/583.` (request): "Allocate flow of 149 to 012-64610-02-055 Deliv Package Id 392"
- ... 72 more in data.json

## 8. Daily and monthly customer and producer nomination intake  ($96/month)

Customers, producers and plants (Calpine, TXU, Reliant, KCS Josey Ranch, Enron Methanol, Forest Oil, Equistar and others) email daily or monthly nomination files and revisions. Logistics forwards them to Daren Farmer and the schedulers, who key them into Sitara, Unify and POPS, set up industrial base, swing and buyback tickets, and confirm volumes back.

- Seen as 131 instances in 112 threads, 1999-12-14 to 2001-11-21 (5.64/month)
- Who: daren.farmer@enron.com (85), tom.acton@enron.com (23), ami.chokshi@enron.com (18), robert.lloyd@enron.com (18), carlos.rodriguez@enron.com (18)
- Where it stalls: Revisions arrive several times within the same period as separate forwards, deal numbers are missing, and mismatches against Sitara are found only after entry. (6 threads with a gap over 48 h)
- Estimate: 20 min each, 60% automatable. Each nomination email is read, forwarded, keyed into Sitara or Unify and confirmed, about 20 minutes including revisions. The files follow a fixed layout per counterparty, so a shared nomination mailbox with parsed intake and a diff against existing deals could remove most of the keying.
- Opportunity: Central nomination mailbox with parsed intake and deal diff: Route all counterparty nominations to one scheduling mailbox and parse the standard files into a staging sheet that flags differences from the current Sitara deals. Schedulers review and approve the changes instead of re-keying every revision.

Evidence:
- `farmer-d/logistics/579.` (occurrence): "Subject: Calpine Daily Gas Nomination"
- `farmer-d/logistics/880.` (occurrence): "As we spoke of this morning."
- `farmer-d/logistics/1027.` (occurrence): "As we spoke about by phone, here is the nomination, Thanks."
- `farmer-d/logistics/1099.` (occurrence): "Yesterdays (10th) as we spoke of by"
- `farmer-d/logistics/1411.` (occurrence): "As we spoke of by phone. Thanks."
- `farmer-d/logistics/1537.` (occurrence): "Subject: Calpine Daily Gas Nomination"
- ... 130 more in data.json

## 9. Monthly hours, activity driver, cost allocation and budget surveys  ($85/month)

Finance, planning and the Operations Pricing Model team send managers monthly hours and activity surveys, RC and labor-distribution reviews, volumetric variance explanations, unfinaled invoice lists, and annual budget and staffing questionnaires. Managers fill them in by hand and return them by a deadline.

- Seen as 73 instances in 62 threads, 2000-01-17 to 2001-11-14 (3.33/month)
- Who: daren.farmer@enron.com (35), pat.clynes@enron.com (20), lisa.csikos@enron.com (18), mary.smith@enron.com (17), rita.wynne@enron.com (16)
- Where it stalls: Responses come back late and individually, so coordinators send mass reminders and resends, and spreadsheets with protected cells or corrupted files need to be redone. (7 threads with a gap over 48 h)
- Estimate: 30 min each, 60% automatable. Sending, filling, chasing and consolidating a survey round costs about 30 minutes per thread across coordinator and managers. A prefilled web form with automatic reminders removes most of the chasing and consolidation.
- Opportunity: Prefilled monthly survey form with automatic reminders: Prefill each manager's survey with last month's answers and headcount, collect responses in one form, and send reminders only to non-responders. The coordinator gets a consolidated sheet instead of merging attachments.

Evidence:
- `farmer-d/logistics/690.` (rework): "I would appreciate you correcting these things for me, and forwarding the"
- `farmer-d/logistics/698.` (rework): "I've given up on the spreadsheet - I couldn't insert the column."
- `farmer-d/logistics/700.` (request): "I would like you allocations back to me no later than Thursday, 1/20 @"
- `farmer-d/logistics/710.` (occurrence): "Attached is the allocation for 1/00 for Texas Operations."
- `farmer-d/logistics/825.` (request): "send me an E-mail containing the following information:"
- `farmer-d/logistics/836.` (request): "check your January 2000 RC report and make sure you were properly charged for"
- ... 69 more in data.json

## 10. Auditor information requests (Arthur Andersen)  ($83/month)

Arthur Andersen sends monthly requests for P&L top sheets, curve shift reports, deal tickets, confirmations and status matrices. The desk controller forwards each one to analysts and collects the documents by hand.

- Seen as 16 instances in 12 threads, 2000-11-07 to 2001-04-05 (3.27/month)
- Who: darron.giron@enron.com (18), jason.wolfe@enron.com (8), chris.walker@enron.com (7), carole.frank@enron.com (4), jennifer.bagwell@enron.com (4)
- Where it stalls: Requests slip past their dates and auditors ask for status a second time. (2 threads with a gap over 48 h)
- Estimate: 60 min each, 30% automatable. Finding owners and gathering tickets, confirmations and top sheets takes about an hour per request. A tracked request log and standing document folders cut the chasing, while selecting and explaining items stays manual.
- Opportunity: Audit request tracker with standing evidence folders: Log each auditor request with an owner and due date, and keep monthly P&L top pages and curve reports in a standard folder. Many items can then be answered by sharing a link.

Evidence:
- `giron-d/sent/516.` (handoff): "Please get this info to me and I will pass it on to AA."
- `giron-d/sent/515.` (handoff): "One more for you.  Because you're special."
- `giron-d/sent/513.` (handoff): "For Oct 2000 I found a Liquidation amount in the Central region"
- `giron-d/sent/521.` (reminder): "Please send it to me 
again so I can follow up."
- `giron-d/sent/517.` (occurrence): "We Schedule C'd the $50M difference."
- `giron-d/sent/332.` (request): "Subject: December New Deals Request"
- ... 12 more in data.json

## 11. Sitara deal ticket corrections and rebooks requested by settlements  ($82/month)

Settlements, accounting, volume management and risk staff ask the deal owner (Daren Farmer on the Texas desk, Darron Giron on the West and origination desks) to change prices, rates, volumes, dates, counterparties or demand charges on Sitara tickets, split or merge deals, refresh transport usage tickets, or back-date deals so volumes pull into Unify and settle. The requests arrive one email at a time, often for months that have already closed.

- Seen as 132 instances in 101 threads, 2000-01-14 to 2001-12-12 (5.76/month)
- Who: daren.farmer@enron.com (53), j..farmer@enron.com (47), darron.giron@enron.com (32), michael.olsen@enron.com (14), megan.parker@enron.com (13)
- Where it stalls: Requests sit unanswered with the single deal owner and need 'have you had a chance' chasers, and fixes after close often need a second correction. (12 threads with a gap over 48 h)
- Estimate: 25 min each, 40% automatable. Most threads are a request, a lookup of the deal, an edit and a 'done' reply, sometimes with a reminder in between: about 25 minutes. A structured change-request form with a tracked queue removes the misrouting and chasing, but checking the right price or volume still needs a person.
- Opportunity: Tracked deal-change request form routed to the deal owner: Replace free-text emails with a form that captures deal number, field, old and new value, production month and reason, routed automatically to the book's owner. Open requests age on a shared list so the requester stops chasing by email.

Evidence:
- `farmer-d/logistics/686.` (request): "Please put in a ticket in sitara to reflect the aforementioned information."
- `farmer-d/logistics/706.` (request): "Please create a spot ticket for gas that commence flowing on 1/14/00 at 8:30"
- `farmer-d/logistics/707.` (rework): "Oooops!  How about 100% IF/HSC LESS $0.10"
- `farmer-d/logistics/712.` (handoff): "Please generate spot tickets in sitara based upon the follow:"
- `farmer-d/logistics/765.` (request): "Please create a one month"
- `farmer-d/logistics/777.` (occurrence): "The new Sitara ticket # is 165331"
- ... 151 more in data.json

## 12. Book flips and bankruptcy book deal moves  ($77/month)

Canadian settlements, credit and legal send lists of deals to flip into FT-US/CAND-ERMS, ENA/ECC, or (after the bankruptcy) the bankruptcy books. Desk controllers forward them to book admins or IT, who move the deals in Tagg and zero them in Sitara, and they produce counterparty value extracts for the estate.

- Seen as 61 instances in 55 threads, 2000-10-17 to 2002-01-31 (3.94/month)
- Who: c..giron@enron.com (34), m..love@enron.com (32), darron.giron@enron.com (32), c..gossett@enron.com (23), s..theriot@enron.com (17)
- Where it stalls: More deals keep appearing after each list, unwinds in Tagg but not Sitara cause rework, and urgent same-day deadlines need clarifying questions and reminders. (2 threads with a gap over 48 h)
- Estimate: 25 min each, 55% automatable. Each list is forwarded, clarified, moved and confirmed across two or three people, about 25 minutes. A rule-based query and a scripted move across both systems handle most of it, with review of exceptions left to a person.
- Opportunity: Rule-driven book move script with exception list: Select deals for a move by counterparty and entity rule, then move them in Tagg and Sitara together with one script. Only deals that fail the rule or have post-petition flow go to a person.

Evidence:
- `giron-d/sent/551.` (request): "moved to the FT-US/CAND-ERMS book before the end of"
- `giron-d/sent/360.` (reminder): "please flip them to the FT-US/CAND-ERMS book right away."
- `giron-d/sent/407.` (request): "but there are several deals"
- `giron-d/sent/575.` (request): "Currently, all of our index deals are in the FT-WEST book."
- `giron-d/sent/460.` (request): "Please move these deals to the FT-US/CAND-ERMS book by the end of tomorrow."
- `giron-d/sent/459.` (request): "There's a deal in the FT-West book that needs to be moved to the 
FT-US/CAND-ERMS book right away."
- ... 66 more in data.json

## 13. Pipeline imbalance and scheduled-versus-actual volume reconciliation  ($76/month)

Schedulers, gas accounting and pipeline marketers reconcile nominated, scheduled, flashed and actual volumes against pipeline and counterparty statements (PG&E/PGEV, Oasis, King Ranch, HL&P, El Paso, park-and-lend). They net contracts, track OBA imbalances and paybacks, and compile owed-gas lists.

- Seen as 67 instances in 57 threads, 2000-01-12 to 2002-03-22 (2.55/month)
- Who: daren.farmer@enron.com (43), pat.clynes@enron.com (18), michelle.lokay@enron.com (16), howard.camp@enron.com (13), rita.wynne@enron.com (12)
- Where it stalls: Discrepancies sit unresolved for weeks while people wait on pipeline statements or argue over who owns legacy imbalances, delaying payments and close. (5 threads with a gap over 48 h)
- Estimate: 60 min each, 35% automatable. These threads span several messages comparing statements, faxed support and system numbers, about an hour per instance. A side-by-side variance report automates the comparison, while netting and negotiation with counterparties stays human.
- Opportunity: Monthly imbalance variance report by pipeline and counterparty: Load pipeline statements alongside internal nominations and allocations and produce a variance report with aging and a named owner per item. Settled items drop off automatically, so the monthly review covers only open differences.

Evidence:
- `farmer-d/logistics/682.` (request): "How do you want to handle this??"
- `farmer-d/logistics/683.` (handoff): "It is the pipelines decision on how to allocate between the shippers"
- `farmer-d/logistics/680.` (request): "Please let me know which"
- `farmer-d/logistics/684.` (request): "This does show up on my meter"
- `farmer-d/logistics/740.` (occurrence): "Attached are the January numbers."
- `farmer-d/logistics/760.` (occurrence): "Attached are the month to date flow volumes."
- ... 86 more in data.json

## 14. Daily P&L, book officialization and month-end flash support  ($75/month)

Desk analysts and controllers run the nightly P&L, officialize post IDs and V@R, approve DPRs, reconcile origination recognition, explain curve shifts to risk, and supply flash, liquidation, PostId, MTM valuation and P&L correction support at month end.

- Seen as 77 instances in 68 threads, 2000-03-07 to 2002-02-04 (3.35/month)
- Who: darron.giron@enron.com (65), c..giron@enron.com (13), richard.tomaski@enron.com (12), robin.rodrigue@enron.com (11), anne.bike@enron.com (7)
- Where it stalls: Misses in officialization and origination are caught only after the fact, and other groups chase for flash and liquidation support the controller has to delegate. (2 threads with a gap over 48 h)
- Estimate: 45 min each, 35% automatable. Threads cover reconciling dollar differences, chasing sign-offs and assembling support, about 45 minutes each. Automated officialization checks and standard support packs help, but explaining P&L and curve moves is analyst judgement.
- Opportunity: Nightly book close checklist with automated miss alerts: Check each night that every book is officialized and that origination matches the schedule, and alert the book admin before morning. Keep standard flash and liquidation support packs so requests are answered from a template.

Evidence:
- `giron-d/sent/703.` (occurrence): "I held back 
$1,087,409 from the MEH book."
- `giron-d/sent/694.` (stall): "after I put in the deals, the system went down and I was not able to get 
them to calc."
- `giron-d/sent/375.` (occurrence): "Your UA4 is 12,000 MMBtu and $103,800."
- `giron-d/sent/373.` (handoff): "Forwarded by Darron C Giron/HOU/ECT on 12/22/2000"
- `farmer-d/logistics/888.` (occurrence): "we attached both a consolidated p&l and an updated prudency schedule."
- `giron-d/sent/765.` (request): "IM CENTRAL failed to recognize 468 (dollars) of the 9,488 that were granted"
- ... 86 more in data.json

## 15. Trading book, curve, mapping and reference data setup  ($54/month)

Desk controllers ask risk and systems staff to create books, regions, business units, curves, pipes and mappings in Tagg, Sitara, TDS and CPR, maintain book admin lists and deal-change approval rules. For NetCo they rebuilt books, curve lists, EOL product mappings, curve files and P&L workbooks.

- Seen as 56 instances in 44 threads, 2000-06-08 to 2002-02-06 (2.8/month)
- Who: darron.giron@enron.com (36), kam.keiser@enron.com (32), c..giron@enron.com (28), scott.palmer@enron.com (26), m..love@enron.com (25)
- Where it stalls: Requests go to several groups, get routed to the wrong team or wait on a prior setup, and come back asking for mapping details, so tight deadlines are missed. (4 threads with a gap over 48 h)
- Estimate: 30 min each, 45% automatable. Each setup involves a spreadsheet of names and mappings sent to several teams with follow-ups, about half an hour. One intake template that feeds all systems removes re-keying and misrouting, but the design choices stay with the desk.
- Opportunity: Single book and curve setup request template: Capture book name, region, traders, curves and mappings once in a standard template that goes to every system owner in a fixed order. Missing fields are caught before submission, not in follow-up emails.

Evidence:
- `giron-d/sent/778.` (request): "We need to break out our Midcon region into two separate books starting with"
- `giron-d/sent/777.` (handoff): "Darron, do you know which pipes these two new business units will be"
- `giron-d/sent/775.` (request): "Please change the subregion code for all ANR ML5 deals from Market to"
- `giron-d/sent/772.` (request): "Please add the following book to Tagg:"
- `giron-d/sent/769.` (handoff): "We need to add a new book in Tagg.  Kam suggested I send the request to you."
- `giron-d/sent/755.` (stall): "I wanted to show you when I sent this and how long it took to set it up."
- ... 64 more in data.json

## 16. Counterparty invoice, price and payment disputes  ($49/month)

Settlements, billing and credit staff take counterparty invoice disputes, unpaid volumes, price mismatches with Sitara, unconfirmed trades and unexplained payments to Daren Farmer, traders or account directors to confirm the deal, then reissue invoices or chase payment.

- Seen as 79 instances in 60 threads, 2000-03-02 to 2002-01-29 (3.45/month)
- Who: daren.farmer@enron.com (44), j..farmer@enron.com (14), katherine.herrera@enron.com (13), julie.meyers@enron.com (12), megan.parker@enron.com (9)
- Where it stalls: Answers depend on one person who may be out, so questions bounce between groups while invoices stay unpaid on the AR aging and counterparties call repeatedly. (7 threads with a gap over 48 h)
- Estimate: 40 min each, 25% automatable. Disputes run several messages across settlements, logistics and traders, about 40 minutes each. A dispute log that attaches the deal and confirmation saves the lookups, but working out the right price and negotiating with the counterparty can't be automated.
- Opportunity: Invoice dispute log with deal and confirmation attached: Open each dispute in a log that automatically attaches the Sitara deal, confirmation and allocation, and assigns it to the deal's trader with an aging clock. Settlements checks status there instead of chasing by email.

Evidence:
- `farmer-d/logistics/867.` (request): "yes let's check the rates on the transport usage tickets."
- `farmer-d/logistics/904.` (request): "We have a purchase deal in the system, 205116, for Feb. 2000 production that 
Amoco does not show."
- `farmer-d/logistics/922.` (request): "We have HSC -0.05 and Mitchell shows HSC - 0.04."
- `farmer-d/logistics/999.` (stall): "Is this still outstanding?  Craig is back in the office now."
- `farmer-d/logistics/929.` (rework): "This 
transaction has not been scheduled correctly."
- `farmer-d/logistics/927.` (request): "I need a desk to desk deal set up at meter 378 for February 2000."
- ... 86 more in data.json

## 17. System access, IDs and environment migration requests  ($47/month)

Staff and managers request Sitara, Enpower, TDS, CAISO ADS, trader IDs, book access, profiles and equipment through approval emails and help desks. During the NetCo/UBS transition they also collected access lists, migrated drives and certified data copies.

- Seen as 57 instances in 56 threads, 2000-09-14 to 2002-02-21 (3.3/month)
- Who: bill.williams@enron.com (25), c..giron@enron.com (13), darron.giron@enron.com (11), kam.keiser@enron.com (9), scott.palmer@enron.com (8)
- Where it stalls: Requests reach the wrong approver or need to be re-sent because records sit with different groups, and migrations slip, so notices go out repeatedly. (1 threads with a gap over 48 h)
- Estimate: 20 min each, 50% automatable. Each access request involves retyping user lists, finding the approver and following up, about 20 minutes. A role-based request form with known approvers cuts that by about half, and approvals still need a person.
- Opportunity: Role-based access request form: Define standard access bundles per role and desk, with named approvers, so a new trader or move triggers a single request. The approver gets one link instead of forwarded emails.

Evidence:
- `farmer-d/logistics/1407.` (request): "Please review and act upon this request."
- `giron-d/sent/618.` (request): "I need access to West deals in Sitara."
- `giron-d/sent/646.` (occurrence): "Please send me at your earliest convenience the following info:"
- `giron-d/sent/789.` (request): "I don't believe I am set up to review as a supervisor in the PEP system."
- `giron-d/sent/523.` (rework): "She 
should be moved to Jeff Gossett."
- `giron-d/sent/511.` (stall): "I see Jennifer Bagwell in the system, but not Christopher Walker."
- ... 57 more in data.json

## 18. HR admin: reviews, recruiting, time reports, expenses and meeting scheduling  ($35/month)

Managers and coordinators collect PRC reviewer lists and feedback, schedule interviews and training, chase time reports and onboarding items, approve Concur expense reports, administer cell phone plans, and arrange team and external meetings through reply-all threads.

- Seen as 74 instances in 59 threads, 2000-05-11 to 2002-03-25 (3.3/month)
- Who: michelle.lokay@enron.com (17), darron.giron@enron.com (15), bill.williams@enron.com (15), audrey.robertson@enron.com (8), c..giron@enron.com (7)
- Where it stalls: Items wait on individual replies, so coordinators re-send chasers and reschedule meetings when people don't respond. (3 threads with a gap over 48 h)
- Estimate: 15 min each, 50% automatable. Most threads are a request, a few replies and a chaser, about 15 minutes in total. Scheduling polls, tracked checklists and automated reminders cover about half of it. People decisions stay manual.
- Opportunity: Tracked admin checklist with auto-reminders: Run review, time report and onboarding collections from a checklist that tracks who has responded and reminds only the rest. Use scheduling polls in place of reply-all threads for meetings.

Evidence:
- `farmer-d/logistics/1104.` (request): "Please confirm to me ASAP (by end"
- `farmer-d/logistics/1117.` (rework): "please submit your list of reviewers to Brenda via e-mail."
- `farmer-d/logistics/1119.` (occurrence): "Janet Wallis"
- `farmer-d/logistics/1121.` (occurrence): "Here's my performance evaluation choices:"
- `farmer-d/logistics/1173.` (reminder): "Each of you have been chosen by one or more of my direct reports to provide"
- `giron-d/sent/794.` (request): "You were identified as a reviewer for Audrey Cook."
- ... 68 more in data.json

## 19. Daily report forwarding and distribution list upkeep  ($27/month)

Staff forward the daily Credit Report, Energy Market Report, HL&P month-to-date flow, Enovate DPR, EES model sheets, Unify extracts and process notices to fixed lists by hand. They also correct misaddressed mail caused by name collisions or out-of-date lists.

- Seen as 109 instances in 98 threads, 1999-12-21 to 2002-02-06 (4.26/month)
- Who: darron.giron@enron.com (65), carole.frank@enron.com (48), bill.williams@enron.com (28), daren.farmer@enron.com (15), kimberly.vaughn@enron.com (9)
- Where it stalls: Forwards bunch up when the forwarder is out, and recipients miss sheets because the lists and addresses are wrong. (5 threads with a gap over 48 h)
- Estimate: 5 min each, 90% automatable. Each is a pure forward with no added content, a few minutes each but almost daily. Sending straight to a maintained distribution list or shared mailbox removes nearly all of it.
- Opportunity: Direct-to-list distribution for daily reports: Have the credit, market and model reports sent straight to a maintained group list or shared mailbox instead of being forwarded by one person. Keep the lists in one owned place so address fixes happen once.

Evidence:
- `farmer-d/logistics/603.` (occurrence): "I have updated the HL&P flow MTD."
- `farmer-d/logistics/630.` (occurrence): "Attached are the most recent numbers."
- `farmer-d/logistics/660.` (occurrence): "Attached are the most recent numbers."
- `farmer-d/logistics/678.` (occurrence): "Here are the most recent numbers."
- `farmer-d/logistics/697.` (occurrence): "The most recent numbers"
- `farmer-d/logistics/644.` (occurrence): "Attached is the best available for December."
- ... 103 more in data.json

## 20. Meter shut-in, pipeline outage and weekend on-call notices  ($22/month)

Gas control, field staff and on-call schedulers email meter shut-ins, pigging, leaks, plant outages, force majeure and weekend pipeline cuts to scheduling, allocation and billing. Recipients must adjust nominations and allocations, and producers sometimes need letters.

- Seen as 44 instances in 31 threads, 2000-01-11 to 2001-11-02 (2.03/month)
- Who: daren.farmer@enron.com (34), gary.hanks@enron.com (20), pat.clynes@enron.com (18), james.mckay@enron.com (17), lauri.allen@enron.com (14)
- Where it stalls: Dates change and notices are re-forwarded, and downstream allocators and billers learn about events late because there is no single log. (8 threads with a gap over 48 h)
- Estimate: 15 min each, 50% automatable. Writing a notice, forwarding updates and checking the effect on noms costs about 15 minutes per thread. A structured event log with automatic distribution replaces re-forwarding, though the scheduling response still needs a person.
- Opportunity: Operational event log with standard notice template: Record every shut-in, outage and weekend cut in one log with meter, dates and expected volume effect, and notify scheduling, allocation and billing from it. Updates change the entry instead of starting new email chains.

Evidence:
- `farmer-d/logistics/702.` (request): "Please let us"
- `farmer-d/logistics/671.` (occurrence): "was shut in due to a leak on a 6" lateral off of"
- `farmer-d/logistics/761.` (occurrence): "The following meters were shut-in for approximately 12 Hours beginning"
- `farmer-d/logistics/681.` (request): "If you have them, would you have someone fax a copy of those letters to met"
- `farmer-d/logistics/1376.` (stall): "Does it make a difference  if the information is communicated via a copy of"
- `farmer-d/logistics/1378.` (handoff): "all and any industrial information to Daren, Gary Hanks, volume management,"
- ... 43 more in data.json

## 21. Desk coverage and responsibility handoffs  ($18/month)

Before absences or role changes, schedulers and managers email who covers which pipelines, meters, counterparties and desks. After reassignments, requests keep arriving at the old owner and have to be redirected by hand.

- Seen as 37 instances in 24 threads, 1999-12-22 to 2002-02-07 (1.45/month)
- Who: carlos.rodriguez@enron.com (14), bill.williams@enron.com (13), jackie.young@enron.com (11), pat.clynes@enron.com (9), aimee.lannou@enron.com (9)
- Where it stalls: The coverage map is rewritten in every email, so requests go to the wrong person and wait until the original owner returns. (3 threads with a gap over 48 h)
- Estimate: 15 min each, 60% automatable. Each handoff email lists tasks by hand and later misrouted requests are forwarded on, about 15 minutes. A maintained coverage roster that people and shared mailboxes consult removes most of that.
- Opportunity: Living desk coverage roster: Keep one roster of owner and backup per pipeline, desk and book, with out-of-office dates. Coverage emails and request routing read from it, so a change is made once.

Evidence:
- `farmer-d/logistics/611.` (handoff): "I have asked Steve Venturatos to be the point person for Texas Operations."
- `farmer-d/logistics/1269.` (handoff): "Oneok transport--daily scheduling"
- `farmer-d/logistics/1301.` (handoff): "please call Mark"
- `farmer-d/logistics/1382.` (handoff): "In my absence please contact"
- `farmer-d/logistics/1501.` (handoff): "Bob C - Daily noms, path ENE and Bridge Back"
- `farmer-d/logistics/1547.` (handoff): "Bob C - Daily noms HPL & ENA, path ENA and Bridge Back"
- ... 31 more in data.json

## 22. EOL to Sitara/Tagg bridge errors and deal linking  ($17/month)

Trade capture and risk watch the EOL bridge for errored or non-standard deals, enter them manually, and cross-link EOL, Sitara and Tagg numbers on every deal. Daily trade recaps feed ticket entry, and test deals are verified by traders.

- Seen as 22 instances in 21 threads, 2000-03-27 to 2002-02-06 (0.98/month)
- Who: darron.giron@enron.com (15), daren.farmer@enron.com (7), pat.clynes@enron.com (4), anne.bike@enron.com (3), jennifer.bagwell@enron.com (3)
- Where it stalls: Bridge failures and missing links surface only when someone downstream can't find the deal, and fix confirmations wait on the support group. (0 threads with a gap over 48 h)
- Estimate: 25 min each, 50% automatable. Each error or missing link means finding the deal across three systems, fixing it and confirming, about 25 minutes. An automatic link-completeness and bridge-error report removes the hunting, though manual entry of non-standard deals remains.
- Opportunity: Daily unlinked and errored deal report: Every morning, list deals that failed the EOL bridge or lack a matching Sitara or Tagg number, assigned to the entering analyst. Unlinked deals are fixed before settlement finds them.

Evidence:
- `farmer-d/logistics/987.` (occurrence): "These trades will error out and will have to be entered manually."
- `farmer-d/logistics/967.` (handoff): "you will need to enter this into Sitara"
- `farmer-d/logistics/1298.` (reminder): "All EOL deals at Katy must stay at the tailgate of the Exxon Katy Plant"
- `farmer-d/logistics/1299.` (request): "Please be careful of EOL deals."
- `farmer-d/logistics/1299.` (stall): "I got a call on Friday evening about this"
- `farmer-d/logistics/1300.` (rework): "Aquila split the volume between two points, that is why the deal changed."
- ... 27 more in data.json

## 23. Pipeline pathing and unclear scheduling ownership  ($12/month)

Schedulers path buybacks, storage withdrawals, swing contracts and historical-month deals in POPS/MOPS using one-off emailed procedures, and senior schedulers list pipelines with unpathed deals or no assigned owner. Managers poll the desk about pipeline coverage and nomination access.

- Seen as 21 instances in 13 threads, 1999-12-14 to 2001-11-21 (0.9/month)
- Who: daren.farmer@enron.com (11), j..farmer@enron.com (10), mandy.mackinnon@enron.com (9), pat.clynes@enron.com (8), stella.morris@enron.com (6)
- Where it stalls: Unpathed deals stay open because nobody is assigned to the pipeline, and late or wrong pathing causes bridge-back errors that are chased for weeks. (3 threads with a gap over 48 h)
- Estimate: 30 min each, 30% automatable. Threads involve listing unpathed deals, working out an owner and repathing, about half an hour each. A published pipeline-owner matrix and pathing SOP would cut the back-and-forth, but the pathing itself is scheduler judgement.
- Opportunity: Pipeline ownership matrix and pathing procedure: Keep one maintained table of the pipeline-to-scheduler assignment and the pathing rules for buybacks, storage and swing deals. Generate a daily unpathed-deals list grouped by owner from POPS/MOPS.

Evidence:
- `farmer-d/logistics/585.` (request): "There are two fields of gas that I am having difficulty with in the Unify"
- `farmer-d/logistics/640.` (stall): "HPL Operational seems to be left unassigned."
- `farmer-d/logistics/613.` (reminder): "Please keep in mind that there are interstate sales"
- `farmer-d/logistics/1008.` (reminder): "Too many 
discrepancies"
- `farmer-d/logistics/1033.` (reminder): "it is critical that we"
- `farmer-d/logistics/663.` (request): "Darren,  we had a situation in December that we need your help to resolve."
- ... 18 more in data.json

## 24. Gas logistics month-end close and bridge back  ($9/month)

Each month the close schedule with bridge-back, mass draft and accrual deadlines is circulated and revised by hand. Schedulers must clear Unify-to-Sitara bridge-back errors before cutoff and assess the impact of bulk Sitara deal changes on Unify paths.

- Seen as 7 instances in 5 threads, 1999-12-15 to 2001-12-14 (0.29/month)
- Who: j..farmer@enron.com (6), lisa.kinsey@enron.com (6), victor.lamadrid@enron.com (6), tammy.jaquet@enron.com (5), robert.superty@enron.com (5)
- Where it stalls: Bridge-back errors are chased to one person close to the cutoff, and revised schedules or bulk changes reach people late or not at all. (1 threads with a gap over 48 h)
- Estimate: 45 min each, 50% automatable. Close coordination involves distributing the schedule, clearing error lists and confirming fixes, about 45 minutes per cycle. A standing calendar plus an automated bridge-back error list routed to owners would remove the redistribution and chasing.
- Opportunity: Month-end close calendar with routed bridge-back error list: Publish the close schedule once to a shared calendar or distribution list instead of forwarding it. Send each scheduler their bridge-back errors automatically each day of close week.

Evidence:
- `farmer-d/logistics/589.` (occurrence): "Unify to Sitara bridge back 1:45p.m. Thursday, Dec 30th (all errors must be"
- `farmer-d/logistics/976.` (occurrence): "Unify to Sitara bridge back 1:45p.m. Friday, March 31st (all errors must be"
- `farmer-d/logistics/629.` (request): "I have to be clear by noon tomorrow"
- `farmer-d/logistics/649.` (request): "Meter 980068 has a bridge back error for 9/99 production."
- `farmer-d/logistics/55.` (rework): "After discussions with Bryce, Rita and myself, attached is the revised schedule."
- `farmer-d/logistics/55.` (handoff): "Please forward to those I have left off the mail list."
- ... 5 more in data.json

## Drafted artifacts

- [Template: Weekly California Capacity Report (fill-in, with pre-send check)](artifacts/01-P23-template--weekly-california-capacity-report--fill-in--with-p.md) (template, P23)
- [Template: No-deal flow exception batch for Daren Farmer](artifacts/02-P01-template--no-deal-flow-exception-batch-for-daren-farmer.md) (template, P01)
- [Template: Daily congestion and ancillary revenue notice, plus PMA and dispute log](artifacts/03-P21-template--daily-congestion-and-ancillary-revenue-notice--plu.md) (template, P21)
- [Checklist: Real-time night-shift Enpower / CAPS / EPE tie-out](artifacts/04-P20-checklist--real-time-night-shift-enpower---caps---epe-tie-ou.md) (checklist, P20)
- [SOP: Portland real-time desk standing procedures and daily position handoff](artifacts/05-P19-sop--portland-real-time-desk-standing-procedures-and-daily-p.md) (sop, P19)
- [Template: Transwestern capacity and amendment request intake](artifacts/06-P22-template--transwestern-capacity-and-amendment-request-intake.md) (template, P22)
- [Checklist: Clearing a meter allocation exception before close](artifacts/07-P05-checklist--clearing-a-meter-allocation-exception-before-clos.md) (checklist, P05)
