---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 535
---

# Codeine

### Codeine: An Overview

Codeine is a naturally occurring opium alkaloid classified as a moderate-to-low efficacy opioid agonist. It is widely used in clinical practice for the management of mild-to-moderate pain and as an antitussive agent to suppress dry, irritating cough. 

> [!warning] Diagram Alert
> Metabolic pathway of Codeine conversion to Morphine via CYP2D6 enzyme

### Mechanism of Action

*   **Receptor Binding:** Like other [[opioid analgesics]], codeine acts by binding to specific [[opioid receptors]] in the [[central nervous system]] and peripheral tissues. It primarily acts as an agonist at the mu-opioid receptor ($\mu$-receptor).
*   **Prodrug Nature:** Codeine itself has very weak affinity for the mu-opioid receptor. It functions largely as a prodrug and must be metabolized in the liver by the enzyme CYP2D6 to its active metabolite, [[morphine]], to exert its primary analgesic effects. 

### Pharmacokinetics (ADME)

The pharmacokinetic profile of codeine is crucial due to its oral efficacy and metabolic requirements.

| Pharmacokinetic Parameter | Value/Characteristic |
| :--- | :--- |
| **Oral Bioavailability** | 50 Â± 7% (Good oral absorption compared to many other opioids) |
| **Plasma Protein Binding** | 7% |
| **Volume of Distribution** | 2.6 Â± 0.3 L/kg |
| **Clearance** | 11 Â± 2 mL/min/kg |
| **Peak Time ($T_{max}$)** | 1.0 Â± 0.5 hours |
| **Half-Life ($t_{1/2}$)** | 2.9 Â± 0.7 hours |
| **Duration of Analgesia** | 3-5 hours |
| **Urinary Excretion** | Negligible in unchanged form |

*   **Metabolic Considerations:** Because codeine relies on CYP2D6 for conversion to morphine, patients with a CYP2D6 polymorphism can have highly variable responses. *Poor metabolizers* will experience inadequate [[analgesia]], while *ultra-rapid metabolizers* are at high risk for opioid toxicity and respiratory depression.

### Clinical Indications

*   **Analgesia:** Used for mild-to-moderate pain. It is frequently co-administered with NSAIDs (NSAIDs), [[paracetamol]] ([[acetaminophen]]), or [[aspirin]]. This combination creates synergistic analgesia, allowing for lower doses of each drug and reducing the incidence of [[Oral Contraceptive Pills#Adverse Effects|adverse effects]].
    *   *Standard Dosing:* The recommended starting oral dose for adults is 30 mg every 3-4 hours. 130 mg of oral codeine is approximately equianalgesic to 10 mg of parenteral morphine.
*   **Antitussive (Cough Suppressant):** At subanalgesic doses (e.g., 10-20 mg up to 4 times a day), codeine effectively suppresses the medullary cough center. It is widely used in cough mixtures for dry, annoying cough that serves no useful physiological purpose.

### Adverse Effects and Precautions

While codeine has a lower addiction liability and causes less respiratory depression than strong opioid agonists like morphine or [[fentanyl]], it still carries significant risks.

*   **Gastrointestinal:** [[Constipation]] is highly prominent because codeine decreases gastrointestinal motility. Nausea and vomiting can also occur.
*   **Neurological:** Drowsiness and [[sedation]] are common. 
*   **Respiratory:** Though limited, high doses can cause respiratory depression. Because it is a respiratory depressant, codeine should be avoided or used with extreme caution in patients with [[bronchial asthma]].
*   **Tolerance and Dependence:** Chronic use can lead to pharmacodynamic tolerance and physical dependence, though the severity is generally less than with stronger opioids. *Note:* Tolerance does not readily develop to the constipation, miosis (constriction of pupils), or convulsions caused by opioids.

### Mnemonic for Codeine 

**CODEINE**
*   **C** - **Cough suppressant** (Potent antitussive)
*   **O** - **Oral administration** is highly effective (~50% bioavailability)
*   **D** - **CYP2D6 Dependent** (It is a prodrug converted to morphine)
*   **E** - **Emesis** (Nausea and vomiting are common side effects)
*   **I** - **Intestinal motility** decreases (Causes severe constipation)
*   **N** - **NSAIDs** & **Paracetamol** (Often combined for synergistic analgesia)
*   **E** - **Equianalgesic dose** is much higher than morphine (130mg oral codeine = 10mg IV morphine)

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
