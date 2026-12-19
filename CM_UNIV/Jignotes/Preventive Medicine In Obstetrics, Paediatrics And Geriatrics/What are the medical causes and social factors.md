---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 283
---

# What are the medical causes and social factors

### **Maternal Mortality in India: Causes and Influencing Factors**

**Medical Causes of Maternal Mortality**
Medical causes are broadly classified into **Direct** (obstetric) and **Indirect** (non-obstetric) causes.

| **Category** | **Specific Causes** | **Prevalence in India (%)** | **Key Details** |
| :--- | :--- | :--- | :--- |
| **Direct Causes** | _Haemorrhage_ | 38% | The single most common cause (Antepartum and Postpartum). |
| | _Sepsis_ | 11% | Puerperal sepsis due to poor hygiene or untreated reproductive tract infections. |
| | _Unsafe Abortion_ | 8% | Complications arising from procedures done by unskilled personnel. |
| | _Hypertensive Disorders_ | 5% | Pre-eclampsia and Eclampsia (convulsions). |
| | _Obstructed Labour_ | 5% | Prolonged or obstructed labour. |
| | _Other Direct Causes_ | 34% | Includes ectopic pregnancies, embolism, and anaesthesia-related complications. |
| **Indirect Causes** | _Anaemia_ | 19% | Most important indirect cause; severely aggravates haemorrhage and sepsis. |
| | _Associated Diseases_ | Variable | Cardiac, renal, hepatic, metabolic, tuberculosis, and malaria. |

*Mnemonic for Direct Medical Causes:* **SHH... OA!** 
*(Think of a doctor silencing a chaotic labour room: "SHH... OA!")*
*   **S**epsis
*   **H**aemorrhage (Most Common)
*   **H**ypertensive disorders (Toxaemia/Eclampsia)
*   **O**bstructed labour
*   **A**bortion (Unsafe)

**Social Factors Influencing Maternal Mortality**
Maternal mortality is deeply rooted in the adverse socio-cultural and economic environment of the society. 

*   **Age at Childbirth:** The optimal child-bearing age is between 20 and 30. There is a very high risk if the mother is below 20 years (teenage pregnancy) or over 30 years of age.
*   **Parity and Birth Interval:** High parity (beyond the third or fifth pregnancy) and short birth intervals (less than 2 years) significantly deplete maternal reserves and elevate mortality risk.
*   **Malnutrition and Poverty:** Undernourishment and a low standard of living lead to poor maternal health and increased susceptibility to infections and anaemia.
*   **Illiteracy and Ignorance:** Lack of female education is directly proportional to poor management of pregnancy, labor, and puerperium, alongside low utilization of healthcare.
*   **Poor Healthcare Access:** Shortage of health manpower, poor communication/transport facilities, and delivery by untrained *dais* (traditional birth attendants) in unhygienic conditions.
*   **Social Customs:** Traditional prejudices, child marriage, lack of decision-making power for women, and the universal mandate to bear children (especially a male child).

*Mnemonic for Social Factors:* **PAIL of MAPS** 
*(A heavy pail of maps to navigate social barriers)*
*   **P**arity (High)
*   **A**ge (<20 or >30)
*   **I**lliteracy
*   **L**ack of transport/healthcare
*   **M**alnutrition
*   **A**bortion (illegal/unsafe practices due to social stigma)
*   **P**overty
*   **S**ocial customs (child marriage, gender inequality)

> [!warning] Diagram Alert
> flowchart showing the interplay of social factors like poverty and illiteracy leading to poor healthcare access, precipitating medical causes like haemorrhage and sepsis, ultimately resulting in maternal death

---

### **Preventive and Social Measures to Reduce Maternal Mortality**

Addressing maternal mortality requires a multipronged approach combining direct medical interventions and broad socio-economic development.

1.  **Early Registration of Pregnancy:** Ensuring the mother is registered within the first trimester (first 12 weeks) to initiate timely tracking and care.
2.  **Antenatal Check-ups (ANC):** A minimum of 3 to 4 ANC visits must be conducted to monitor the progress of pregnancy and detect "high-risk" factors early.
3.  **Dietary Supplementation:** Routine distribution of Iron and Folic Acid (IFA) tablets to correct and prevent _anaemia_.
4.  **Tetanus and Malaria Prophylaxis:** Administration of Tetanus Toxoid (TT) doses and anti-malaria prophylaxis in endemic areas.
5.  **Clean Delivery Practices:** Ensuring home deliveries are conducted using the "5 Cleans" (clean hands, surface, blade, cord tie, and stump) by skilled birth attendants or trained village-level workers (ASHAs/ANMs).
6.  **Institutional Deliveries:** Promoting delivery in hospitals/PHCs, especially for women with bad obstetric history or risk factors, supported by demand-side financing schemes like _Janani Suraksha Yojana (JSY)_.
7.  **Prevention and Treatment of Complications:** Early detection and prompt management/referral for conditions like eclampsia, malpresentations, ruptured uterus, and pre-existing medical conditions (Diabetes, TB, Hypertension).
8.  **Promotion of Family Planning:** Encouraging spacing of births and limiting family size to a maximum of two children to prevent the physical exhaustion of high parity.
9.  **Safe Abortion Services:** Expanding access to safe Medical Termination of Pregnancy (MTP) to prevent deaths from illegal and septic abortions.
10. **Maternal Death Review (MDR):** Identifying every maternal death and systematically searching for its cause at the community and facility level (e.g., using verbal autopsy/RHIME) to prevent future occurrences.

*Mnemonic for Preventive Measures:* **CARS DEFEND**
*   **C**lean delivery practices
*   **A**bortion services (Safe MTP)
*   **R**egistration (Early)
*   **S**upplementation (Diet/IFA)
*   **D**eath review (Maternal Death Audit)
*   **E**mergency complication management
*   **F**amily planning
*   **E**xaminations (3-4 ANC visits)
*   **N**o infections (TT/Malaria prophylaxis)
*   **D**eliveries in institutions (JSY)

**Clinical Relevance:**
The **"Risk Approach"** is the cornerstone of maternal health. By universally screening all pregnant women during routine ANC visits, frontline workers can identify high-risk pregnancies (e.g., severe anaemia, hypertensive disorders, malpresentation) and ensure timely referral to First Referral Units (FRUs) equipped for *Comprehensive Emergency Obstetric Care (CEmOC)*. Timely intervention directly prevents the progression of manageable complications into fatal outcomes.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
