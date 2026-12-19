---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 524
Date: 2026-09-18
Time: 19:04
video link:
---

# 5-Hydroxyindoleacetic Acid

### Overview of 5-Hydroxyindoleacetic Acid (5-HIAA)

5-Hydroxyindoleacetic acid (often abbreviated as [[5-Hydroxyindoleacetic Acid|5-HIAA]]) is the principal catabolic and excretory end-product of [[serotonin]] (5-hydroxytryptamine). It is heavily utilized in clinical biochemistry as a primary diagnostic marker for [[Neuroendocrine Neoplasms#Carcinoid Tumors|carcinoid tumors]] and other conditions affecting serotonin metabolism. 

Serotonin itself is synthesized from [[tryptophan]], an essential aromatic and heterocyclic amino acid containing an indole ring.

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic pathway from the amino acid Tryptophan to Serotonin, and its subsequent degradation by Monoamine Oxidase to form 5-Hydroxyindoleacetic Acid (5-HIAA) for urinary excretion

### Enzymatic Synthesis and Degradation
*   **Precursor:** The aromatic amino acid tryptophan is hydroxylated and then decarboxylated to form serotonin. Serotonin is primarily synthesized and stored in the argentaffin cells (also known as enterochromaffin cells) of the gastrointestinal tract, as well as in the brain, mast cells, and platelets.
*   **Degradation Enzyme:** Serotonin is catabolized into 5-HIAA by the action of the enzyme [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO). 
*   **Excretion:** The resulting 5-HIAA is filtered by the kidneys and excreted as a waste product in the urine.

### Diagnostic Testing and Reference Values

The clinical measurement of 5-HIAA is typically performed using a 24-hour urine collection because tumor secretion of serotonin and subsequent 5-HIAA excretion can be highly intermittent. 

*   **Normal Range:** The normal physiological urinary excretion of 5-HIAA ranges between 2 to 7 mg/day (some references cite < 5 mg/day).
*   **Diagnostic Threshold for Carcinoid Syndrome:** Urinary 5-HIAA exceeding 25 mg/day is highly diagnostic for [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]].
*   **Metastatic Disease Threshold:** In cases of functioning metastatic carcinoid tumors, 5-HIAA values are often drastically elevated, frequently exceeding 350 mg/day.

### Pre-Analytical Considerations (Patient Preparation)
Certain foods and medications can cause false-positive or false-negative results by interfering with the assay or introducing exogenous sources of 5-HIAA. Patients must be strictly instructed to stop all interfering medications and avoid specific dietary items for **72 hours prior to urine collection**.

**Dietary Restrictions:**
Patients must avoid foods naturally rich in serotonin or 5-HIAA:
*   Avocado
*   Banana
*   Red plum
*   Pineapple
*   Tomato

> **Mnemonic:** **PART B** 
> To remember the foods that interfere with the 5-HIAA test:
> **P**ineapple
> **A**vocado
> **R**ed plum
> **T**omato
> **B**anana

**Pharmacological Restrictions:**
The following medications can alter urinary 5-HIAA levels and should be excluded prior to testing:
*   Cough syrup containing glycerol guaiacolate (guaifenesin)
*   Non-steroidal anti-inflammatory drugs (NSAIDs) such as [[indomethacin]]

### Clinical Significance of Urinary 5-HIAA

The measurement of urinary 5-HIAA is crucial for differential diagnosis in various metabolic and systemic conditions.

#### Table: Conditions Associated with Altered Urinary 5-HIAA Levels
| Pathological State | Associated Conditions |
| :--- | :--- |
| **Elevated 5-HIAA** | â€¢ Carcinoid tumors (particularly of the gut or bronchus)<br>â€¢ Tropical sprue<br>â€¢ Whipple's disease<br>â€¢ Oat cell carcinoma of the bronchus |
| **Decreased 5-HIAA** | â€¢ Depression<br>â€¢ Small intestinal resection<br>â€¢ [[Phenylketonuria]] (PKU)<br>â€¢ Hartnup disease |

### Focus: Carcinoid Syndrome
Carcinoid syndrome occurs when carcinoid tumorsâ€”which are neuroendocrine tumors originating from the argentaffin cellsâ€”secrete massive amounts of serotonin directly into the systemic circulation. 

**Key Clinical Features:**
*   **Cutaneous:** Intermittent flushing and sweating.
*   **Gastrointestinal:** Severe, intermittent diarrhea.
*   **Cardiovascular/Respiratory:** Hypotension (or fluctuating hypertension) and bronchoconstriction.
*   **Nutritional:** Patients may develop pellagra-like symptoms due to the excessive diversion of tryptophan away from the [[Vitamin B3|niacin]] (Vitamin B3) synthesis pathway toward serotonin production. 

*Diagnostic Confirmation:* Repeated testing for elevated serum serotonin and urinary 5-HIAA is the gold standard for confirmation.

---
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
