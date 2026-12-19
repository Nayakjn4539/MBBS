---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 706
---

# Urate Nephropathy

### Pathogenesis of Urate Nephropathy

Urate nephropathy is a pathological condition characterized by the precipitation of [[Uric Acid Synthesis Inhibitors|uric acid]] within the kidney, which can rapidly lead to [[Acute renal failure|renal failure]]. 

*   **Source of Uric Acid:** Uric acid is a natural metabolic breakdown product of cellular [[DNA]].
*   **Mechanism of Injury:** When excessive cellular breakdown occurs, massive amounts of uric acid enter the systemic circulation, causing [[Gout and Hyperuricemia|hyperuricemia]]. The elevated uric acid filters through the glomerulus and concentrates in the renal tubules.
*   **Role of pH:** The precipitation of uric acid is strongly favored by an acidic urinary pH, which markedly decreases the solubility of the molecule.

> [!warning] Diagram Alert
> flowchart showing the breakdown of DNA to uric acid, its precipitation in acidic urine, and the subsequent development of urate nephropathy and uric acid stones

### Aetiology and Associated Conditions

The development of urate nephropathy and subsequent renal failure is classically associated with conditions causing massive cellular turnover or impaired excretion. 

1.  **Tumour Lysis Syndrome:** This is a potentially fatal complication seen in rapidly proliferating neoplasms, such as [[Burkitt lymphoma]]. As the tumour cells die rapidly (often following chemotherapy), they release massive quantities of intracellular components, leading to hyperuricemia, [[hyperkalemia]], and [[hypocalcemia]].
2.  **[[Hepatocellular Carcinoma#Paraneoplastic Syndromes|Paraneoplastic Syndromes]]:** Certain malignant tumours can induce hyperuricemia that leads to uric acid precipitation and acute renal failure, acting independently of direct tumour invasion.
3.  **[[Multiple Myeloma]]:** Patients often develop hyperuricemia resulting from the necrosis of the tumour mass, which is further exacerbated by the uraemia seen in myeloma-associated renal failure.
4.  **Gout:** A systemic metabolic disorder characterized by altered purine metabolism, leading directly to high levels of systemic uric acid.
5.  **Dehydration:** A severe lack of body water concentrates the urine and creates an acidic environment, acting as a major catalyst for uric acid precipitation. 

> **Mnemonic for Causes of Uric Acid Precipitation:**
> Remember the acronym **MUD G**out to recall the primary risk factors!
> *   **M**alignant tumours (and Tumour lysis syndrome)
> *   **U**raemia (e.g., in multiple myeloma)
> *   **D**ehydration
> *   **Gout**

### Uric Acid Stones (Urolithiasis)

A common morphological and clinical consequence of excess renal uric acid is the formation of uric acid stones within the collecting system. 

| Feature | Description |
| :--- | :--- |
| **Incidence** | Accounts for approximately 6% of all renal calculi. |
| **Primary Causes** | Gout, dehydration, malignant tumours, and idiopathic causes. |
| **Pathogenesis** | Driven primarily by an acidic urinary pH paired with the decreased solubility of uric acid. |
| **Gross Morphology** | Stones are classically smooth, yellow to brownish in colour, hard in consistency, and typically present as multiple stones. |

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
