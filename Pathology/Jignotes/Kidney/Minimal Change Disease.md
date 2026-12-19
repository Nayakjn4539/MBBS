---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 686
---

# Minimal Change Disease

### Overview of Minimal Change Disease
Minimal change disease (also frequently referred to as lipoid nephrosis) is a primary glomerular disease and the most common cause of[[General Medicine/Jignotes/Renal/Nephrotic Syndrome|Nephrotic Syndrome]] in children, typically presenting between the ages of 2 and 4 years. 

### Etiology and Pathogenesis

*   **Primary Mechanism**: The exact pathogenesis of the disease remains unknown. However, it is fundamentally associated with the loss of polyanions in the glomerular basement membrane.
*   **Immune Mediation**: The glomerular damage is mediated by abnormal [[Cytokines|cytokines]] released from [[T cells]]. 
*   **Mechanism of Proteinuria**: The cytokine-induced damage leads to the structural alteration of podocytes. This impairs the filtration barrier function of the kidney and results in selective proteinuria (predominantly the loss of [[albumin]], while larger proteins like [[immunoglobulins]] are spared).

### Clinical Features

*   **Target Demographic**: Peak incidence occurs in early childhood (2-4 years of age).
*   **Presentation**: Patients typically present with a classic nephrotic syndrome. 
*   **Urinalysis**: Characterized by massive, selective proteinuria without significant hematuria.

### Pathological Findings

> [!warning] Diagram Alert
> illustration comparing the normal appearance of a glomerulus under light microscopy with the characteristic effacement and fusion of podocyte foot processes seen under electron microscopy in minimal change disease

*   **Gross Appearance**: The affected kidneys may present as a large white kidney (pale, soft, and grey in color).
*   **Microscopic Examination**: The diagnosis is confirmed by a combination of light, immunofluorescence, and electron microscopy findings. 

| Microscopy Modality | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy (LM)** | The glomeruli appear completely normal. Lipid droplets or vacuolation may be observed in the proximal tubule cells as they reabsorb excess lipoproteins. |
| **Electron Microscopy (EM)** | **Diagnostic hallmark**: Diffuse effacement and fusion of the podocyte foot processes. |
| **[[Immunofluorescence]] (IF)** | Completely negative for immune complex deposits (often termed "nil deposit disease"). |

### Treatment and Prognosis

*   **Management**: The condition is highly responsive to [[Topical and Systemic Corticosteroids|corticosteroids]].
*   **Outcome**: The overall prognosis is excellent due to its robust steroid responsiveness.

### Mnemonic

To remember the key features of Minimal Change Disease for exams, use the mnemonic **MCDS**:
*   **M** - **M**inimal change on Light Microscopy (Normal)
*   **C** - **C**hildren (Most common age group: 2-4 years)
*   **D** - **D**isappearing / Effaced foot processes on EM
*   **S** - **S**elective proteinuria and **S**teroid responsive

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
