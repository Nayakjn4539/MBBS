---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 334
---

# What are Essential obstetric care available to all

### **Essential Obstetric Care in India**

**Essential Obstetric Care (EOC)** is a fundamental component of the Reproductive and Child Health (RCH) Programme in India. It intends to provide basic, life-saving maternity services to all pregnant women to ensure a safe pregnancy, successful childbirth, and healthy puerperium. 

The primary aim of EOC is to provide a continuum of care that significantly reduces Maternal Mortality Ratio (MMR) and Infant Mortality Rate (IMR).

#### **The Four Core Pillars of Essential Obstetric Care**
Essential obstetric care is delivered through a well-structured community and facility-based approach, focusing on four primary pillars:

**1. Early Registration of Pregnancy**
*   Pregnancy must be registered ideally in the **<u>first trimester</u>** (within 12–16 weeks).
*   *Purpose:* Establishes a baseline for health monitoring, allows for timely initiation of supplements, and ensures the mother is tracked via the Mother and Child Tracking System (MCTS).

**2. Antenatal Care (ANC) Check-ups**
*   Provision of a minimum of **<u>3 to 4 antenatal check-ups</u>** by an ANM (Auxiliary Nurse Midwife) or Medical Officer. 
*   *Key Interventions during ANC:*
    *   **Monitoring Progress:** Weight gain, blood pressure, and abdominal examination. 
    *   **Supplementation:** Iron and Folic Acid (IFA) tablets to prevent nutritional anemia (100 days minimum).
    *   **Immunization:** Two doses of Tetanus Toxoid (TT) or Td vaccine to prevent maternal and neonatal tetanus.
    *   **Risk Detection:** Early identification of *"high-risk"* pregnancies (e.g., pre-eclampsia, anemia, malpresentation) for prompt referral to First Referral Units (FRUs).

**3. Safe Delivery**
*   Provision of safe delivery either at home by a skilled birth attendant or promotion of **<u>Institutional Delivery</u>**.
*   If a home delivery occurs, it MUST follow the **"5 Cleans"** rule for thorough asepsis:
    *   *Clean hands*
    *   *Clean surface*
    *   *Clean razor blade* (for cord cutting)
    *   *Clean cord tie*
    *   *Clean cord stump* (no unhygienic applicants)

**4. Postnatal Care (PNC)**
*   Provision of a minimum of **<u>3 postnatal check-ups</u>**.
*   *Key Interventions during PNC:*
    *   Monitoring the postnatal recovery of the mother (uterine involution, lochia).
    *   Detecting puerperal complications (e.g., postpartum hemorrhage, puerperal sepsis).
    *   Initiation and promotion of early and exclusive breastfeeding.
    *   Counseling on diet, hygiene, and **family planning** (spacing methods or puerperal sterilization).

---

#### **Ideal Antenatal Visit Schedule (As per National Guidelines)**
| Visit Number | Period of Gestation (POG) | Primary Focus |
| :--- | :--- | :--- |
| **1st Visit** | Within 12 weeks | Registration, baseline investigations (Hb, Urine, Blood group, VDRL, HIV), TT-1, start IFA. |
| **2nd Visit** | Between 14 and 26 weeks | Fetal growth monitoring, TT-2, anomaly screening. |
| **3rd Visit** | Between 28 and 34 weeks | Monitor for pre-eclampsia, anemia, and fetal lie. *Must be seen by a Medical Officer*. |
| **4th Visit** | 36 weeks to Term | Birth preparedness, complication readiness, and counseling for institutional delivery. |

---

### **Mnemonic to Remember EOC Components**
To remember the 4 pillars of Essential Obstetric Care, just remember:
> 💡 **"<u>E</u>arly <u>A</u>unties <u>S</u>afely <u>P</u>ush"**
> *   **E** = **E**arly Registration
> *   **A** = **A**ntenatal Checkups
> *   **S** = **S**afe Delivery
> *   **P** = **P**ostnatal Care

---

### **Clinical Relevance**
*   **Triage and Prevention:** While childbirth is a normal physiological process, roughly 15% of pregnancies develop unpredictable complications. Essential Obstetric Care acts as a community-level triage system. By tracking pregnant women, healthcare workers can prevent direct causes of maternal mortality (like severe anemia and eclampsia) and ensure that women who develop obstructed labor or postpartum hemorrhage (PPH) are rapidly referred for **Emergency Obstetric Care (EmOC)** at higher centers. 
*   **Neonatal Impact:** Proper EOC directly reduces the Perinatal Mortality Rate (PNMR) and Neonatal Mortality Rate (NNMR) by ensuring interventions like maternal tetanus immunization, maternal nutrition counseling, and clean cord care practices.

> [!warning] Diagram Alert
> Flowchart illustrating the continuum of Essential Obstetric Care starting from Early Registration, moving through Antenatal Care Checkups, leading to Safe Delivery (Home vs. Institution), and concluding with Postnatal Care & Family Planning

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
