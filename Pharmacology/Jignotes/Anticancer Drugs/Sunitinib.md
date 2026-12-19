---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1309
---

# Sunitinib

### Overview of Sunitinib
Sunitinib is an orally active, small-molecule synthetic antineoplastic agent belonging to the class of tyrosine kinase inhibitors (TKIs). It acts primarily as an [[angiogenesis inhibitor]] and antitumour drug by blocking multiple intracellular signaling pathways essential for tumour growth and vascularization.

### Mechanism of Action
Sunitinib functions as a multi-kinase inhibitor. It readily enters cells and competitively blocks [[Adenosine Triphosphate|ATP]] binding to the tyrosine kinase domain of several key receptors. This action prevents the phosphorylation and subsequent activation of angiogenic regulatory proteins and downstream signaling cascades. 

The primary [[receptor tyrosine kinases]] targeted by sunitinib include:
*   Vascular endothelial growth factor receptor 2 (VEGFR-2)
*   Platelet-derived growth factor receptor (PDGFR) $\alpha$ and $\beta$
*   c-KIT (stem cell factor receptor)
*   RET kinase

> [!warning] Diagram Alert
> Mechanism of action of Sunitinib blocking multiple receptor tyrosine kinases at the cell membrane and preventing downstream intracellular signaling

### Pharmacokinetics
*   **Absorption:** Well absorbed upon oral administration.
*   **Metabolism:** Extensively metabolized in the liver, primarily by the [[cytochrome P450]] isoenzyme CYP3A4. 
*   **Half-life:** It possesses a prolonged elimination half-life (tÂ½) of approximately 100 hours.

### Clinical Indications
Sunitinib is specifically indicated for the management of the following malignancies:
1.  **Metastatic renal cell carcinoma (RCC):** Used as a primary or standard treatment option.
2.  **Gastrointestinal stromal tumour ([[Gastrointestinal Stromal Tumours|GIST]]):** Specifically indicated for metastatic or progressive cases that are refractory and resistant to [[imatinib]] therapy.

### Dosage and Administration
*   **Dose:** The standard dosage is 37.5 mg to 50 mg given orally once daily (OD). 
*   **Regimen Cycles:** Traditionally administered in 4-week continuous cycles. However, modern regimens also employ a "2-week on, 1-week off" cycle to manage toxicity and improve tolerability.

### Adverse Effects
Because sunitinib non-selectively inhibits multiple tyrosine kinases, it presents with a broader and more common range of adverse effects compared to highly targeted monoclonal antibodies like [[bevacizumab]]. 

Key adverse effects include:
*   **Cardiovascular:** [[Cardiovascular Diseases\|Hypertension]] (very common), bleeding/haemorrhages, and rarely [[Heart failure|congestive heart failure]] (CHF).
*   **Renal:** [[Proteinuria]].
*   **Endocrine:**[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]].
*   **Gastrointestinal:** [[Diarrhoea]].
*   **Dermatological:** Rashes, hand-foot skin reactions.
*   **Haematological:** [[Neutropenia]].
*   **General:** Severe fatigue and weakness (asthenia).

***Mnemonic to remember Sunitinib side effects: "SHARP BND"***
*   **S**kin rashes
*   **H**ypertension / **H**ypothyroidism / **H**eart failure (CHF)
*   **A**sthenia (weakness/fatigue)
*   **R**enal issues (proteinuria)
*   **P**ain in joints/muscles
*   **B**leeding
*   **N**eutropenia
*   **D**iarrhoea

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
