# Checklist: Real-time night-shift Enpower / CAPS / EPE tie-out

*CHECKLIST for opportunity P20 (rank #4): Real-time Enpower/CAPS deal entry and schedule reconciliation. Est. 1.7 h/month, $143/month at $85/h.*

# Real-time night shift: Enpower / CAPS / EPE tie-out

**Owner:** the Portland real-time shift on duty (shift lead signs the bottom). **Escalation:** Bill Williams. Tick every box; if you cannot, write why in the notes, because Houston reads a blank EPE sheet as "not done" [12].

## 1. Counterparty checkout (start HE 19, finish by HE 21)
- [ ] Use Enpower Path Confirmation for checkouts and cuts, not Lotus Notes [3].
- [ ] Check out with every major marketer and utility each night (AEP, Avista, Calpine, Duke, Dynegy, El Paso Merchant, Reliant, SMUD, TransAlta, Pinnacle West, SRP, PNM, PSCO, Pacificorp and the rest of the standing list) [1].
- [ ] Started by HE 19, all done by HE 21 [2].
- [ ] Skip the Northwest counterparties (SCL, TCL, PSPL, BPAP, GCPUD, EWEB, IPC, MPC, SNPD, WWP); BPA already checks them [4].
- [ ] Record any cut as a Path Confirm in Enpower Path Confirmation [3].

## 2. Cuts
- [ ] Every cut is notated and the notes go in the accordion folder [9].
- [ ] If a generator or utility cuts a schedule into California, phone the California HA desk and state the MW you are underscheduling load by [8].
- [ ] Ask the counterparty to keep the path going around us; if they cannot, bow out gracefully with "L - D's" [13].

## 3. Finals and reports (CAPS)
- [ ] Weekend or holiday: import DA finals, then create DA finals in CAPS [5].
- [ ] Only then import HA finals and create the HA report [6].
- [ ] If a final is missing, the CISO may not have published that hour. Look in the load zones for missing hour-ahead finals and pull them in one at a time [7].
- [ ] Run the final report only after all finals are in; SQL errors have blocked this report before, so call the shift lead if it fails [6].

## 4. Book routing (prevents SAR variances)
- [ ] A buy from any desk (for example ST-CALI) needs a sale from that desk to WHourly or WBOM, then do Enpower as normal [10].
- [ ] The interdesk sale does not pull up in scheduling, so route it in Enpower to the physical buy by the other desk [10].

## 5. EPE schedule sheet and reconciliation
- [ ] Compare the EPE schedule sheet in Excel with Enpower and CAPS for every hour, especially lending MW, SPS MW and cancelled tags. A past error showed lending at 75 MW from PSCO instead of 50 MW [11].
- [ ] Complete the EPE Reconciliation sheet even when there are no variances [12].

## Hand-off note (end of shift)
List: counterparties not reached, cuts and who was told, finals missing, variances and the deal numbers used to fix them.

---

## Evidence

[1] `williams-w3/sent_items/86.`: "You must check out with all major marketers and utilities each night."
[2] `williams-w3/sent_items/86.`: "These checkouts should be started in HE 19 and finished by HE 21."
[3] `williams-w3/sent_items/86.`: "Record cut paths in Enpower Path Confirmation, not Lotus Notes."
[4] `williams-w3/sent_items/86.`: "Northwest counterparties are checked out by BPA and do not need to be checked again by us"
[5] `williams-w3/sent_items/37.`: "If it is a weekend (or holiday), we first need to import DA finals and then create DA finals in CAPS."
[6] `williams-w3/sent_items/37.`: "We have had some problems recently with the creation of HA finals, with SQL errors, and as a result we have not been able to run reports."
[7] `williams-w3/sent_items/37.`: "Sometimes it helps to pull the missing hour-ahead finals in individually."
[8] `williams-w3/sent_items/62.`: "we must call the HA desk at California and tell them the increment that we will be underscheduling our load by."
[9] `williams-w3/sent_items/62.`: "All CUTS must be notated and the notes must be put in the accordion folders"
[10] `williams-w3/sent_items/312.`: "When buying from any desk on the floor, you should have a sale from that desk (say ST-CALI) to either WHourly or WBOM"
[11] `williams-w3/inbox/79.`: "Lending is wrong in the EPE schedules (it is 75mw from PSCO instead of 50mw)."
[12] `williams-w3/sent_items/417.`: "Houston will assume that no one ran the CARP if the sheet has no entries."
[13] `williams-w3/sent_items/62.`: "Try to have the counterparties continue any paths around us."
