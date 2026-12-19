---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 134
---
# MDT for Leprosy

# [[Multidrug Therapy of Leprosy\|Multi-Drug Therapy (MDT)]] for Leprosy

MDT is the standard treatment strategy recommended by the **WHO** and implemented under the **[[National Leprosy Eradication Programme]] (NLEP)**. It involves the use of a combination of drugs to treat leprosy, primarily to combat resistance against single-drug therapy (Dapsone monotherapy).

### 🎯 Objectives of MDT
1.  **Interrupt Transmission:** Renders infectious cases non-infectious rapidly.
2.  **Prevent Drug Resistance:** Using multiple drugs prevents the emergence of resistant strains of *[[Mycobacterium leprae]]*.
3.  **Cure & Prevent Disability:** Ensures early cure and reduces the risk of deformities.

---

### 📋 Operational Classification for Treatment
Before starting MDT, patients are classified based on the number of skin lesions and nerve involvement,,,:

| Type | **[[Leprosy\|Paucibacillary]] (PB)** | **Multibacillary (MB)** |
| :--- | :--- | :--- |
| **Skin Lesions** | 1 to 5 lesions | 6 or more lesions |
| **Nerve Involvement** | No nerve / Only 1 nerve | More than 1 nerve |
| **Skin Smear** | Negative at all sites | Positive at any site |

---

### 💊 MDT Regimens (Adults)
Drugs are supplied in **Blister Calendar Packs** (Patient-wise boxes) to ensure compliance.

#### 1. Paucibacillary (PB) Regimen
*   **Duration:** 6 months (Must be completed within 9 months).
*   **Color of Blister Pack:** Green.

| Drug | Dosage | Frequency |
| :--- | :--- | :--- |
| **[[Rifampicin]]** | 600 mg | **Once Monthly** (Supervised) |
| **[[Dapsone]]** | 100 mg | **Daily** (Self-administered) |

#### 2. Multibacillary (MB) Regimen
*   **Duration:** 12 months (Must be completed within 18 months).
*   **Color of Blister Pack:** Red.

| Drug | Dosage | Frequency |
| :--- | :--- | :--- |
| **Rifampicin** | 600 mg | **Once Monthly** (Supervised) |
| **[[Clofazimine]]** | 300 mg | **Once Monthly** (Supervised) |
| **Clofazimine** | 50 mg | **Daily** (Self-administered) |
| **Dapsone** | 100 mg | **Daily** (Self-administered) |

> **Note for Children (10-14 years):** Doses are reduced. Rifampicin 450 mg, Dapsone 50 mg, Clofazimine 150 mg (monthly) and 50 mg (alternate days).

> [!warning] Diagram Alert
> MDT Blister Packs showing the calendar arrangement of pills for PB and MB leprosy

---

### ⚠️ Pharmacology & Side Effects
The "Big Three" drugs in MDT have distinct characteristics and side effects-,:

**1. Rifampicin (Bactericidal)**
*   *Action:* Highly bactericidal; kills 99.9% of bacilli.
*   *Side Effects:* **Hepatotoxicity**, flu-like syndrome, thrombocytopenia.
*   *Patient Advice:* Warn the patient that **urine/sweat will turn orange/red** (harmless).

**2. Dapsone (Bacteriostatic)**
*   *Action:* Weak bactericidal/bacteriostatic.
*   *Side Effects:* **Hemolytic anemia** (check Hb before starting), Methaemoglobinaemia, Exfoliative dermatitis, **Dapsone Syndrome** (fever, rash, lymphadenopathy).
*   *Caution:* Avoid in Sulpha allergy.

**3. Clofazimine (Bacteriostatic + Anti-inflammatory)**
*   *Action:* Weak anti-leprosy effect but suppresses **Lepra Reactions**.
*   *Side Effects:* **Reddish-black skin discoloration** (reversible), ichthyosis (dry scaling skin), GI upset.

**💡 Mnemonic for Side Effects:**
*   **R**ifampicin $\rightarrow$ **R**ed Urine
*   **D**apsone $\rightarrow$ **D**ecreased Hb (Anemia)
*   **C**lofazimine $\rightarrow$ **C**olored Skin

---

### 🏥 Surveillance (Follow-up)
After completion of treatment, patients are monitored for relapse,,:
*   **Paucibacillary (PB):** Yearly clinical exam for **2 years**.
*   **Multibacillary (MB):** Yearly clinical exam for **5 years**.

### 🌟 Clinical Relevance
*   **Pregnancy:** MDT is considered **safe** during pregnancy and lactation. Treatment should be continued as leprosy exacerbates during pregnancy.
*   **Reactions:** If a patient develops a **[[Lepra Reaction]]** (Type 1 or ENL) during treatment, **DO NOT STOP MDT**. Manage the reaction with steroids (Prednisolone) or analgesics while continuing leprosy treatment.
*   **Defaulter:** A patient who has not collected treatment for 12 consecutive months.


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
