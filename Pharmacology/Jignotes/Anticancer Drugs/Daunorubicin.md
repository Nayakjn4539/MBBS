---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1286
---

# Daunorubicin

Daunorubicin is a potent chemotherapeutic agent belonging to the anthracyclines class of antitumor antibiotics. It is heavily utilized in the management of hematological malignancies and is known for its distinct efficacy and characteristic toxicity profile.

### Classification
* **Class:** Antitumor antibiotics 
* **Subclass:** Anthracyclines (Related to [[doxorubicin]], [[idarubicin]], [[epirubicin]], and [[mitoxantrone]])

---

### Mechanism of Action
Like other anthracyclines, daunorubicin targets the cell's genetic material and replication machinery through multiple pathways:
* **DNA Intercalation:** Inserts itself between base pairs of the DNA double helix, causing structural distortion and inhibiting both [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]].
* **Topoisomerase II Inhibition:** Interacts with the enzyme topoisomerase II, preventing the resealing of the DNA double helix and leading to irreversible DNA strand breaks.
* **Free Radical Generation:** Undergoes electron reduction to form oxygen free radicals (iron-dependent mechanism), which directly damage cell membranes and [[DNA]]. *Note: This free radical generation is heavily responsible for its characteristic cardiotoxicity.*

> [!warning] Diagram Alert
> flowchart showing the mechanism of anthracycline-induced free radical generation and DNA damage leading to apoptosis, alongside the protective role of dexrazoxane

---

### Therapeutic Uses
Daunorubicin is primarily used in the treatment of hematological malignancies.
* **[[Acute Myeloid Leukemia]] (AML):** Used prominently as first-line therapy for the induction of remission in AML, almost always in combination with [[cytarabine]] (often referred to as the "7+3 regimen").

---

### Pharmacokinetics and Administration
* **Route of Administration:** Exclusively via the intravenous route (IV). 
* **Metabolism & Excretion:** Undergoes extensive hepatic metabolism. 
* **Dose Adjustments:** Requires dose reduction in the presence of hepatic dysfunction.

---

### Adverse Effects
The side effect profile of daunorubicin is similar to other anthracyclines but requires intense clinical vigilance. 

#### 1. Cardiotoxicity (Most Notorious)
* **Pathophysiology:** Mediated by iron-induced oxygen free radicals. The heart is particularly susceptible due to lower levels of protective antioxidant enzymes (like [[superoxide dismutase]]).
* **Clinical Presentation:** Can present acutely as [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] or chronically as a dose-dependent, irreversible [[dilated cardiomyopathy]] progressing to [[Heart failure|congestive heart failure]].
* **Prevention:** Administer dexrazoxane (an iron-chelating agent) to reduce free radical formation in the myocardium. 

#### 2. Myelosuppression
* Represents the primary dose-limiting toxicity.
* Causes profound bone marrow depression (notably [[neutropenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]]), leading to a high risk of opportunistic infections and bleeding.

#### 3. General Chemotherapy Toxicities
* [[Alopecia Areata|Alopecia]] (hair loss)
* Stomatitis (oral ulcers)
* Gastrointestinal issues: Nausea, vomiting, and abdominal cramps.
* **Tumor Lysis Syndrome:** Rapid destruction of large numbers of leukemia cells can lead to dangerous metabolic derangements (e.g., [[Gout and Hyperuricemia|hyperuricemia]], [[hyperkalemia]]).
* **Vesicant Properties:** Extravasation during IV infusion can cause severe local [[tissue necrosis]].

---

### Drug Interactions

| Interacting Drug | Clinical Consequence of Interaction |
| :--- | :--- |
| **[[Trastuzumab]]** | Synergistic increase in the risk of severe cardiotoxicity. Concomitant use should generally be avoided. |
| **[[Phenytoin]]** | Daunorubicin can decrease the plasma levels and efficacy of phenytoin, risking breakthrough seizures. |
| **[[Digoxin]]** | Daunorubicin decreases the gastrointestinal absorption and therapeutic levels of oral digoxin. |

---

### Monitoring Parameters
Due to its narrow therapeutic index and severe toxicities, strict monitoring is mandatory:
1. **Cardiac Function:** Baseline and serial assessments using Echocardiography (ECHO) or MUGA scan to monitor Left Ventricular Ejection Fraction (LVEF).
2. **Complete Blood Count (CBC):** Frequent monitoring to guide dosing and manage severe myelosuppression.
3. **Hepatic Function Tests:** Baseline and regular assessment of liver enzymes and [[bilirubin]] (requires dose adjustment in hepatic dysfunction).
4. **[[Renal Function Tests]]:** To monitor metabolic clearance and complications arising from tumor lysis syndrome.

---

### ðŸ§  Mnemonic for Daunorubicin Toxicity
Remember the word **"DAUN"**:
* **D** - **Dexrazoxane** prevents **D**ilated cardiomyopathy
* **A** - **Alopecia** & **Abdominal cramps**
* **U** - **[[Uric Acid Synthesis Inhibitors|Uric acid]]** elevation (from Tumor Lysis Syndrome)
* **N** - **Neutropenia** (severe bone marrow depression)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
