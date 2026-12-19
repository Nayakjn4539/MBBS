---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 709
---

# Light Chain Cast Nephropathy

### **Light Chain Cast Nephropathy (Myeloma Kidney / Myeloma Nephropathy)**

**Light Chain Cast Nephropathy** is the most common form of renal involvement in patients with **[[Multiple Myeloma]]**. Functional **Renal impairment** is a frequent and serious clinical manifestation, with renal pathology developing in approximately 50% of patients and overt **[[Acute renal failure|Renal failure]]** occurring in about 25% of cases.

---

### **Pathogenesis**
The development of **Myeloma Kidney** is directly tied to the toxic effects of excess circulating light chains. The mechanism involves both direct tubular toxicity and physical obstruction.

1. **Filtration of Light Chains:** Neoplastic **Plasma cells** produce excessive low-molecular-weight **Immunoglobulin light chains** (most often **Kappa light chains**). These free light chains, also known as **Bence Jones proteins**, are easily filtered across the **Glomerulus** into the tubular fluid.
2. **Interaction with Tubular Proteins:** In the **Distal convoluted tubules**, the excess light chains combine and co-precipitate with **Tamm-Horsfall proteins** (normal urinary glycoproteins secreted by the ascending loop of Henle and distal tubules). 
3. **Role of Acidic pH:** Not all light chains are nephrotoxic. The toxicity and precipitation are highly dependent on the microenvironment; precipitation into dense casts is heavily favored by an acidic pH of the **Tubular fluid**.
4. **Cast Formation and Obstruction:** The precipitated complexes form large **Tubular casts** that physically obstruct the tubular lumen.
5. **Inflammatory Response:** The casts induce local epithelial injury, leading to a profound **Interstitial inflammatory reaction**.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Light Chain Cast Nephropathy from the production of Bence Jones proteins to tubular cast formation and subsequent renal failure

---

### **Morphologic Features**

The diagnosis can often be confirmed through a **Renal biopsy**, which reveals highly characteristic histologic changes primarily affecting the tubulointerstitial compartment.

| Feature | Microscopic Findings |
| :--- | :--- |
| **Tubular Casts** | Distinctive **Eosinophilic casts** that frequently appear fractured or laminated within the **Distal convoluted tubules**. |
| **Cellular Reaction** | Casts are characteristically surrounded by **Multinucleate giant cells** (macrophage reaction to the foreign protein material) and varying numbers of mononuclear **Inflammatory cells**. |
| **Interstitium** | Peritubular **Interstitial inflammatory reaction** accompanied by progressive **Interstitial fibrosis** and tubular atrophy over time. |
| **Glomeruli** | Glomeruli are typically normal in pure cast nephropathy, though they may show separate pathologies like **[[Amyloidosis]]** or **Monoclonal immunoglobulin deposition disease** in myeloma patients. |

---

### **Clinical Manifestations**

**Myeloma Nephropathy** presents clinically as a progressive decline in renal function. 

*   **Renal Insufficiency**: May present acutely (often precipitated by dehydration, hypercalcemia, or nephrotoxic drugs) or as progressive **[[Chronic renal failure]]**.
*   **Bence Jones proteinuria**: Excess free light chains are excreted in the urine. Notably, urine dipsticks (which primarily detect albumin) may be negative or only weakly positive; specific testing like urine protein electrophoresis (UPEP) is required to detect the light chains.
*   **Other Causes of Renal Failure in Myeloma**: While cast nephropathy is the primary cause, renal failure in **Multiple Myeloma** can also be compounded by:
    *   **[[Hypercalcemia]]** (due to bone destruction).
    *   **[[Gout and Hyperuricemia|Hyperuricemia]]** (from tumor necrosis and cell turnover).
    *   Glomerular deposition of **AL Amyloid**.
    *   Direct infiltration of the kidney by neoplastic **Myeloma cells**.

---

### **Mnemonic for Multiple Myeloma Manifestations**
To remember the core clinical features indicating end-organ damage in **Multiple Myeloma**, use the mnemonic **CRAB**:
*   **C** = **Calcium elevation** (Hypercalcemia)
*   **R** = **Renal insufficiency** (primarily due to **Light Chain Cast Nephropathy**)
*   **A** = **[[Definition and Classification of Anemia|Anemia]]** (Normocytic normochromic, due to marrow replacement)
*   **B** = **Bone lesions** (Lytic bone lesions/bone pain)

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
