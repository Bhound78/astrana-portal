"""
data.py — All data for Astrana Health Practice Portal Streamlit App
"""

PATIENTS = [
    {"id":1,"name":"James K.","dob":"08/14/1948","sex":"M","mbi":"1EG4-B45-XK52","plan":"Anthem MA","program":"ACO REACH","risk":"High","raf":2.1,"pcp":"Dr. Ramirez","lastVisit":"03/10/26","awvDue":"Overdue 12mo","awvType":"G0439","openGaps":6,"eligible":True,"phone":"(909) 555-0134","email":"jkrantz@email.com","dx":["CHF (I50.32)","T2DM (E11.9)","CKD Stage 3 (N18.3)","Afib (I48.91)"],"tocStatus":"urgent","dischDate":"03/20/26","dischFrom":"Riverside Community Hospital","dischDx":"CHF Exacerbation","wfSteps":[True,False,False,False,False,False],"callLog":[{"dt":"03/20/26 7:12AM","outcome":"Left Voicemail","notes":"Left message re discharge, requested callback"}]},
    {"id":2,"name":"Maria G.","dob":"03/12/1949","sex":"F","mbi":"3CQ7-K21-MH78","plan":"Blue Shield MA","program":"MSSP ACO","risk":"High","raf":1.8,"pcp":"Dr. Ramirez","lastVisit":"03/20/26","awvDue":"Today","awvType":"G0438","openGaps":5,"eligible":True,"phone":"(951) 555-0289","email":"mgonzalez@email.com","dx":["T2DM (E11.65)","CKD Stage 3 (N18.3)","HTN (I10)","Obesity (E66.01)"],"tocStatus":None},
    {"id":3,"name":"Patricia S.","dob":"12/22/1952","sex":"F","mbi":"5RN8-P12-XM91","plan":"LA Care","program":"MSSP ACO","risk":"Medium","raf":1.4,"pcp":"Dr. Ramirez","lastVisit":"03/17/26","awvDue":"Overdue 8mo","awvType":"G0439","openGaps":3,"eligible":True,"phone":"(310) 555-0445","email":"psanchez@email.com","dx":["COPD (J44.1)","HTN (I10)","Hypothyroid (E03.9)"],"tocStatus":"warning","dischDate":"03/17/26","dischFrom":"Loma Linda Medical Center","dischDx":"COPD Exacerbation","wfSteps":[True,True,False,False,False,False],"callLog":[{"dt":"03/17/26 10:22AM","outcome":"Patient Answered","notes":"Patient stable. Scheduled 7-day follow-up 3/24"},{"dt":"03/18/26 2:15PM","outcome":"Patient Answered","notes":"Confirmed meds — Spiriva refill needed"}]},
    {"id":4,"name":"Henry W.","dob":"11/14/1958","sex":"M","mbi":"7HT2-A93-YP14","plan":"Anthem MA","program":"ACO REACH","risk":"Low","raf":0.9,"pcp":"Dr. Chen","lastVisit":"03/15/26","awvDue":"Due in 4mo","awvType":"G0439","openGaps":1,"eligible":True,"phone":"(909) 555-0678","email":"hwilson@email.com","dx":["UTI (N39.0)","HTN (I10)"],"tocStatus":"normal","dischDate":"03/15/26","dischFrom":"Arrowhead Regional Medical","dischDx":"UTI, Sepsis — resolved","wfSteps":[True,True,True,False,False,False],"callLog":[{"dt":"03/15/26 11:00AM","outcome":"Patient Answered","notes":"Feeling better. Antibiotics course finished."}]},
    {"id":5,"name":"Dorothy H.","dob":"01/07/1947","sex":"F","mbi":"2KL9-B37-CM45","plan":"Blue Shield MA","program":"ACO REACH","risk":"High","raf":2.3,"pcp":"Dr. Park","lastVisit":"01/08/26","awvDue":"Overdue 14mo","awvType":"G0438","openGaps":7,"eligible":True,"phone":"(951) 555-0901","email":"dhopkins@email.com","dx":["CHF (I50.9)","Afib (I48.0)","T2DM (E11.9)","CKD Stage 4 (N18.4)","Depression (F32.1)"],"tocStatus":"urgent","dischDate":"03/19/26","dischFrom":"Desert Regional Medical Center","dischDx":"Atrial Fibrillation with RVR","wfSteps":[True,False,False,False,False,False],"callLog":[]},
    {"id":6,"name":"Robert T.","dob":"07/28/1951","sex":"M","mbi":"4QW3-H76-BT23","plan":"Wellcare MA","program":"MSSP ACO","risk":"Medium","raf":1.2,"pcp":"Dr. Ramirez","lastVisit":"03/15/26","awvDue":"Due in 2mo","awvType":"G0439","openGaps":2,"eligible":True,"phone":"(760) 555-0332","email":"rthomas@email.com","dx":["CAD (I25.10)","HTN (I10)","Hyperlipidemia (E78.5)"],"tocStatus":None},
    {"id":7,"name":"Alice N.","dob":"05/03/1960","sex":"F","mbi":"8BV1-K54-PD67","plan":"Anthem MA","program":"ACO REACH","risk":"High","raf":1.9,"pcp":"Dr. Ramirez","lastVisit":"12/14/25","awvDue":"Overdue 4mo","awvType":"G0439","openGaps":4,"eligible":True,"phone":"(909) 555-0213","email":"anelson@email.com","dx":["T2DM (E11.9)","CAD (I25.10)","COPD (J44.1)","Depression (F33.0)"],"tocStatus":"normal","dischDate":"03/18/26","dischFrom":"Loma Linda University Hospital","dischDx":"Pneumonia — CAP","wfSteps":[True,True,True,True,False,False],"callLog":[{"dt":"03/18/26 9:00AM","outcome":"Patient Answered","notes":"Discharged home. Feels weak but improving. F/U scheduled 3/25."}]},
    {"id":8,"name":"George F.","dob":"04/22/1944","sex":"M","mbi":"6NM7-C21-QE89","plan":"LA Care","program":"MDPCP","risk":"High","raf":2.5,"pcp":"Dr. Park","lastVisit":"02/01/26","awvDue":"Overdue 6mo","awvType":"G0438","openGaps":8,"eligible":True,"phone":"(310) 555-0754","email":"gfletcher@email.com","dx":["ESRD (N18.6)","T2DM (E11.22)","CHF (I50.32)","PVD (I73.9)","Dementia (F03.90)"],"tocStatus":"urgent","dischDate":"03/20/26","dischFrom":"Riverside University Health System","dischDx":"Diabetic foot ulcer, cellulitis","wfSteps":[True,False,False,False,False,False],"callLog":[]},
    {"id":9,"name":"Linda M.","dob":"09/18/1955","sex":"F","mbi":"9PQ4-D65-RT12","plan":"Anthem MA","program":"ACO REACH","risk":"Medium","raf":1.1,"pcp":"Dr. Chen","lastVisit":"03/05/26","awvDue":"Overdue 10mo","awvType":"G0439","openGaps":3,"eligible":True,"phone":"(951) 555-0567","email":"lmorgan@email.com","dx":["HTN (I10)","T2DM (E11.9)","Anxiety (F41.1)"],"tocStatus":None},
    {"id":10,"name":"Thomas B.","dob":"06/30/1953","sex":"M","mbi":"5HT2-A93-YP14","plan":"LA Care","program":"MDPCP","risk":"Medium","raf":1.3,"pcp":"Dr. Ramirez","lastVisit":"01/12/26","awvDue":"Due Soon","awvType":"G0438","openGaps":4,"eligible":"review","phone":"(818) 555-0441","email":"tbrown@email.com","dx":["CAD (I25.10)","T2DM (E11.9)","CKD Stage 2 (N18.2)"],"tocStatus":None},
]

QUALITY_GAPS = [
    {"pid":1,"pname":"James K.","measure":"HbA1c Control (<8%)","hedis":"CDC","due":"Overdue 14mo","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":5,"pname":"Dorothy H.","measure":"Colorectal Cancer Screening","hedis":"COL-E","due":"Last: 2017","who":"ma","pts":5,"status":"open","category":"cancer"},
    {"pid":2,"pname":"Maria G.","measure":"HbA1c Control (<8%)","hedis":"CDC","due":"Overdue 14mo","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":7,"pname":"Alice N.","measure":"Breast Cancer Screening","hedis":"BCS","due":"Last: 2022","who":"ma","pts":5,"status":"open","category":"cancer"},
    {"pid":6,"pname":"Robert T.","measure":"Statin Therapy ASCVD","hedis":"SPC","due":"Not prescribed","who":"provider","pts":5,"status":"open","category":"cardiac"},
    {"pid":1,"pname":"James K.","measure":"Kidney Health Evaluation","hedis":"KED","due":"No eGFR this year","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":8,"pname":"George F.","measure":"Comprehensive Diabetes Care","hedis":"CDC-BP","due":"BP >140/90","who":"ma","pts":5,"status":"open","category":"diabetes"},
    {"pid":3,"pname":"Patricia S.","measure":"COPD Assessment (CAT)","hedis":"SPD","due":"No assessment 2025","who":"ma","pts":5,"status":"open","category":"other"},
    {"pid":9,"pname":"Linda M.","measure":"PHQ-9 Depression Screen","hedis":"DMS","due":"No screen 2026","who":"ma","pts":5,"status":"open","category":"behavioral"},
    {"pid":2,"pname":"Maria G.","measure":"Nephrology Referral (CKD3)","hedis":"KED","due":"No referral on file","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":4,"pname":"Henry W.","measure":"Pneumococcal Vaccine","hedis":"PCV-E","due":"No vaccine on file","who":"ma","pts":5,"status":"open","category":"immunizations"},
    {"pid":5,"pname":"Dorothy H.","measure":"PHQ-9 Depression Screen","hedis":"DMS","due":"No screen 2026","who":"ma","pts":5,"status":"open","category":"behavioral"},
    {"pid":7,"pname":"Alice N.","measure":"HbA1c Control (<8%)","hedis":"CDC","due":"Overdue 8mo","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":10,"pname":"Thomas B.","measure":"Colorectal Cancer Screening","hedis":"COL-E","due":"Overdue 2 years","who":"ma","pts":5,"status":"open","category":"cancer"},
    {"pid":6,"pname":"Robert T.","measure":"Eye Exam — Diabetic","hedis":"EED","due":"No exam 2025","who":"provider","pts":5,"status":"open","category":"diabetes"},
    {"pid":8,"pname":"George F.","measure":"Influenza Vaccine","hedis":"IVA","due":"No vaccine 2025-26","who":"ma","pts":5,"status":"open","category":"immunizations"},
    {"pid":1,"pname":"James K.","measure":"Medication Adherence (Beta-Blocker)","hedis":"MAD","due":"PDC <80%","who":"provider","pts":5,"status":"closed","category":"cardiac"},
    {"pid":3,"pname":"Patricia S.","measure":"Spirometry on File","hedis":"SPD","due":"No spirometry 2024","who":"ma","pts":5,"status":"open","category":"other"},
    {"pid":9,"pname":"Linda M.","measure":"Breast Cancer Screening","hedis":"BCS","due":"Last: 2021","who":"ma","pts":5,"status":"open","category":"cancer"},
    {"pid":2,"pname":"Maria G.","measure":"Foot Exam — Diabetic","hedis":"CDC-FE","due":"No exam on file","who":"provider","pts":5,"status":"open","category":"diabetes"},
]

CLAIMS_DATA = [
    {"id":"CLM-2026-3401","pt":"Maria G.","dos":"03/20/26","cpt":"G0438","icd":"Z00.00","amount":218,"status":"paid","payer":"Blue Shield MA","denial":""},
    {"id":"CLM-2026-3400","pt":"Robert T.","dos":"03/15/26","cpt":"G0439-25","icd":"Z00.00","amount":186,"status":"paid","payer":"Wellcare MA","denial":""},
    {"id":"CLM-2026-3399","pt":"James K.","dos":"03/10/26","cpt":"99215","icd":"I50.32","amount":243,"status":"paid","payer":"Anthem MA","denial":""},
    {"id":"CLM-2026-3398","pt":"Dorothy H.","dos":"03/08/26","cpt":"G0439","icd":"Z00.00","amount":186,"status":"rejected","payer":"Blue Shield MA","denial":"CO-4: Missing modifier 25 on same-day E&M"},
    {"id":"CLM-2026-3397","pt":"Alice N.","dos":"03/05/26","cpt":"99214","icd":"J44.1","amount":198,"status":"paid","payer":"Anthem MA","denial":""},
    {"id":"CLM-2026-3396","pt":"George F.","dos":"02/28/26","cpt":"G0438","icd":"Z00.00","amount":218,"status":"rejected","payer":"LA Care","denial":"CO-97: Duplicate claim — prior auth required"},
    {"id":"CLM-2026-3395","pt":"Henry W.","dos":"02/25/26","cpt":"99215","icd":"N39.0","amount":243,"status":"paid","payer":"Anthem MA","denial":""},
    {"id":"CLM-2026-3394","pt":"Linda M.","dos":"02/20/26","cpt":"G0439","icd":"Z00.00","amount":186,"status":"rejected","payer":"Anthem MA","denial":"CO-4: Missing modifier on AWV"},
    {"id":"CLM-2026-3393","pt":"Thomas B.","dos":"02/15/26","cpt":"99213","icd":"I25.10","amount":152,"status":"pending","payer":"LA Care","denial":"Under review — auth pending"},
    {"id":"CLM-2026-3392","pt":"Patricia S.","dos":"02/10/26","cpt":"G0439-25","icd":"Z00.00","amount":186,"status":"paid","payer":"LA Care","denial":""},
    {"id":"CLM-2026-3391","pt":"James K.","dos":"02/05/26","cpt":"99215","icd":"N18.3","amount":243,"status":"rejected","payer":"Anthem MA","denial":"CO-16: Missing secondary diagnosis"},
    {"id":"CLM-2026-3390","pt":"George F.","dos":"02/01/26","cpt":"99215","icd":"N18.6","amount":243,"status":"paid","payer":"LA Care","denial":""},
    {"id":"CLM-2026-3389","pt":"Dorothy H.","dos":"01/28/26","cpt":"99214","icd":"I48.0","amount":198,"status":"rejected","payer":"Blue Shield MA","denial":"CO-236: Timely filing exceeded"},
    {"id":"CLM-2026-3388","pt":"Robert T.","dos":"01/25/26","cpt":"G0438","icd":"Z00.00","amount":218,"status":"paid","payer":"Wellcare MA","denial":""},
]

SCHEDULE_TODAY = [
    {"id":1,"name":"Maria G.","dob":"1949","type":"AWV Initial (G0438)","provider":"Dr. Ramirez","appt":"9:00 AM","awvDue":"Today","status":"with-provider","risk":"High"},
    {"id":2,"name":"Robert T.","dob":"1951","type":"PCP Office Visit","provider":"Dr. Ramirez","appt":"9:30 AM","awvDue":"Due Jun","status":"waiting","risk":"Medium"},
    {"id":3,"name":"Patricia S.","dob":"1952","type":"TOC Follow-up","provider":"Dr. Ramirez","appt":"10:00 AM","awvDue":"Overdue","status":"checked-in","risk":"Medium"},
    {"id":4,"name":"Dorothy H.","dob":"1947","type":"PCP Office Visit","provider":"Dr. Park","appt":"10:30 AM","awvDue":"Overdue","status":"scheduled","risk":"High"},
    {"id":5,"name":"George F.","dob":"1944","type":"Chronic Care Mgmt","provider":"Dr. Park","appt":"11:00 AM","awvDue":"Overdue","status":"scheduled","risk":"High"},
    {"id":6,"name":"Henry W.","dob":"1958","type":"TOC Follow-up","provider":"Dr. Chen","appt":"11:30 AM","awvDue":"Due Jul","status":"completed","risk":"Low"},
    {"id":7,"name":"Linda M.","dob":"1955","type":"AWV Subsequent (G0439)","provider":"Dr. Chen","appt":"1:00 PM","awvDue":"Overdue","status":"scheduled","risk":"Medium"},
    {"id":8,"name":"Thomas B.","dob":"1953","type":"PCP Office Visit","provider":"Dr. Ramirez","appt":"1:30 PM","awvDue":"Due Soon","status":"scheduled","risk":"Medium"},
    {"id":9,"name":"Alice N.","dob":"1960","type":"AWV Subsequent (G0439)","provider":"Dr. Ramirez","appt":"2:00 PM","awvDue":"Overdue","status":"no-show","risk":"High"},
    {"id":10,"name":"Frank D.","dob":"1946","type":"PCP Office Visit","provider":"Dr. Park","appt":"2:30 PM","awvDue":"Overdue","status":"scheduled","risk":"High"},
]

STAFF = [
    {"name":"Rosa Martinez","role":"Medical Assistant","tasks":52,"pts":156,"est":"$312","toc":18,"chartprep":22,"gaps":12,"login":True},
    {"name":"Tanya Reyes","role":"Medical Assistant","tasks":44,"pts":132,"est":"$264","toc":14,"chartprep":18,"gaps":12,"login":True},
    {"name":"Kevin Lin","role":"Front Desk","tasks":41,"pts":82,"est":"$164","toc":0,"chartprep":0,"gaps":0,"login":True},
    {"name":"Sandra Kim","role":"Front Desk","tasks":38,"pts":76,"est":"$152","toc":0,"chartprep":0,"gaps":0,"login":True},
    {"name":"Mike Peterson","role":"Biller","tasks":26,"pts":52,"est":"$104","toc":0,"chartprep":0,"gaps":0,"login":True},
    {"name":"Jennifer Wu","role":"Care Navigator","tasks":47,"pts":141,"est":"$282","toc":20,"chartprep":15,"gaps":12,"login":False},
]

PROVIDERS_ROSTER = [
    {"name":"Dr. Ana Ramirez","npi":"1234567890","spec":"Family Medicine","ehr":"Elation 4.2","pcmh":"Level 3","programs":"ACO+MA","att":"Mar 1, 2026","status":"done"},
    {"name":"Dr. David Chen","npi":"0987654321","spec":"Internal Medicine","ehr":"Athena 21.0","pcmh":"Not Certified","programs":"ACO","att":"Feb 28, 2026","status":"done"},
    {"name":"Dr. James Park","npi":"1122334455","spec":"Geriatrics","ehr":"ECW 12.1","pcmh":"Pending","programs":"MDPCP","att":"OVERDUE","status":"overdue"},
    {"name":"Dr. Maria Santos","npi":"5566778899","spec":"Family Medicine","ehr":"Elation 4.2","pcmh":"Level 2","programs":"MA+MSSP","att":"Mar 3, 2026","status":"done"},
    {"name":"Dr. Kevin Pham","npi":"2244668800","spec":"Internal Medicine","ehr":"Epic 2024","pcmh":"Not Certified","programs":"ACO","att":"OVERDUE","status":"overdue"},
]

WF_PATIENTS = [
    {"id":1,"name":"Maria G.","type":"AWV Initial (G0438)","provider":"Dr. Ramirez","appt":"9:00","checkin":"8:52","roomed":"9:08","provIn":"9:22","provOut":"10:01","checkout":"10:12"},
    {"id":2,"name":"Robert T.","type":"PCP Office Visit","provider":"Dr. Ramirez","appt":"9:30","checkin":"9:25","roomed":"9:38","provIn":"10:05","provOut":"10:28","checkout":"10:35"},
    {"id":3,"name":"Patricia S.","type":"TOC Follow-up","provider":"Dr. Ramirez","appt":"10:00","checkin":"9:58","roomed":"10:12","provIn":"10:34","provOut":"11:05","checkout":"11:14"},
    {"id":4,"name":"Dorothy H.","type":"PCP Office Visit","provider":"Dr. Park","appt":"10:30","checkin":"10:28","roomed":"","provIn":"","provOut":"","checkout":""},
    {"id":5,"name":"George F.","type":"Chronic Care Mgmt","provider":"Dr. Park","appt":"11:00","checkin":"","roomed":"","provIn":"","provOut":"","checkout":""},
    {"id":6,"name":"Henry W.","type":"TOC Follow-up","provider":"Dr. Chen","appt":"11:30","checkin":"11:25","roomed":"11:38","provIn":"11:52","provOut":"12:18","checkout":"12:26"},
    {"id":7,"name":"Linda M.","type":"AWV Subsequent (G0439)","provider":"Dr. Chen","appt":"13:00","checkin":"","roomed":"","provIn":"","provOut":"","checkout":""},
    {"id":8,"name":"Thomas B.","type":"PCP Office Visit","provider":"Dr. Ramirez","appt":"13:30","checkin":"","roomed":"","provIn":"","provOut":"","checkout":""},
]

PAYER_DATA = {
    "all": {
        "label":"All Payers Combined","lives":2340,"awvRate":74,"awvGoal":85,"awvRank":"#22 of 47",
        "raf":1.34,"rafGoal":1.40,"rafPeer":1.18,
        "starRating":3.2,"starGoal":4.0,"starRank":"#24 of 47",
        "encounters":{"pmpy":15.0,"pcpPmpy":6.0,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"vals":[11.2,12.1,12.8,13.4,14.1,15.0],"pcp":[4.1,4.5,4.8,5.2,5.7,6.0]},
        "ed":{"adK":65.9,"ipAdK":49.95,"ipAcr":21,"goal":55,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"ed":[58.2,61.4,63.8,60.1,64.2,65.9],"ip":[44.1,46.2,47.8,45.3,48.6,49.95]},
        "snf":{"adK":3.63,"alos":18.0,"goalAdK":3.0,"goalAlos":14,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"adKvals":[2.8,3.1,3.4,3.2,3.5,3.63],"alosVals":[15,16,17,16,17,18]},
    },
    "anthem": {
        "label":"Anthem Medicare Advantage","lives":890,"awvRate":78,"awvGoal":85,"awvRank":"#14 of 47",
        "raf":1.42,"rafGoal":1.50,"rafPeer":1.18,
        "starRating":3.5,"starGoal":4.0,"starRank":"#18 of 47",
        "encounters":{"pmpy":16.2,"pcpPmpy":6.8,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"vals":[12.1,13.0,13.8,14.2,15.1,16.2],"pcp":[4.8,5.2,5.6,5.9,6.4,6.8]},
        "ed":{"adK":58.4,"ipAdK":44.2,"ipAcr":24,"goal":55,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"ed":[52.1,54.3,56.0,53.8,57.1,58.4],"ip":[39.2,41.0,42.8,40.5,43.2,44.2]},
        "snf":{"adK":3.12,"alos":16.2,"goalAdK":3.0,"goalAlos":14,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"adKvals":[2.6,2.8,3.0,2.9,3.1,3.12],"alosVals":[14,15,16,15,16,16]},
    },
    "blueshield": {
        "label":"Blue Shield Medicare Advantage","lives":620,"awvRate":71,"awvGoal":85,"awvRank":"#28 of 47",
        "raf":1.28,"rafGoal":1.35,"rafPeer":1.18,
        "starRating":3.1,"starGoal":4.0,"starRank":"#26 of 47",
        "encounters":{"pmpy":14.6,"pcpPmpy":5.8,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"vals":[10.8,11.6,12.2,12.9,13.6,14.6],"pcp":[3.9,4.2,4.5,4.9,5.3,5.8]},
        "ed":{"adK":68.2,"ipAdK":52.1,"ipAcr":19,"goal":55,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"ed":[60.4,63.1,65.8,62.4,66.9,68.2],"ip":[45.8,47.6,49.2,46.8,50.4,52.1]},
        "snf":{"adK":4.02,"alos":19.8,"goalAdK":3.0,"goalAlos":14,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"adKvals":[3.2,3.5,3.8,3.6,3.9,4.02],"alosVals":[17,18,19,18,19,20]},
    },
    "lacare": {
        "label":"LA Care","lives":510,"awvRate":68,"awvGoal":80,"awvRank":"#31 of 47",
        "raf":1.19,"rafGoal":1.30,"rafPeer":1.18,
        "starRating":2.9,"starGoal":3.5,"starRank":"#33 of 47",
        "encounters":{"pmpy":13.8,"pcpPmpy":5.4,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"vals":[10.1,10.8,11.4,12.0,12.9,13.8],"pcp":[3.5,3.8,4.1,4.4,4.9,5.4]},
        "ed":{"adK":72.6,"ipAdK":55.8,"ipAcr":18,"goal":60,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"ed":[64.2,67.1,69.8,66.2,71.0,72.6],"ip":[48.4,50.2,52.4,49.8,53.6,55.8]},
        "snf":{"adK":4.21,"alos":20.4,"goalAdK":3.5,"goalAlos":16,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"adKvals":[3.4,3.7,4.0,3.8,4.1,4.21],"alosVals":[18,19,20,19,20,20]},
    },
    "wellcare": {
        "label":"Wellcare Medicare Advantage","lives":320,"awvRate":76,"awvGoal":85,"awvRank":"#19 of 47",
        "raf":1.38,"rafGoal":1.45,"rafPeer":1.18,
        "starRating":3.4,"starGoal":4.0,"starRank":"#20 of 47",
        "encounters":{"pmpy":15.4,"pcpPmpy":6.2,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"vals":[11.8,12.6,13.2,13.8,14.6,15.4],"pcp":[4.4,4.8,5.1,5.4,5.8,6.2]},
        "ed":{"adK":62.8,"ipAdK":47.4,"ipAcr":22,"goal":55,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"ed":[56.4,58.8,60.4,57.9,61.2,62.8],"ip":[42.6,44.2,45.8,43.4,46.1,47.4]},
        "snf":{"adK":3.44,"alos":17.2,"goalAdK":3.0,"goalAlos":14,"months":["Oct","Nov","Dec","Jan","Feb","Mar"],"adKvals":[2.9,3.1,3.3,3.2,3.4,3.44],"alosVals":[15,16,17,16,17,17]},
    },
}
