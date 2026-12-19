---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1313
---

# Immunomodulatory Imides (IMiDs)

Immunomodulatory imides, commonly referred to as **IMiDs**, are a class of anticancer drugs and [[immunosuppressants]] known for their pleiotropic effects on the immune system, tumor microenvironment, and intracellular protein degradation pathways. 

### Key Drugs in the Class
*   **1st Generation:** [[Thalidomide]]
*   **2nd Generation:** [[Lenalidomide]]
*   **3rd Generation:** Pomalidomide

---

### Mechanism of Action
The anti-tumor and immunomodulatory effects of IMiDs are highly complex and multi-factorial, primarily involving the targeted degradation of critical transcription factors and alteration of the tumor microenvironment.

**1. Targeted Protein Degradation (Primary Intracellular Mechanism)**
*   IMiDs enter the cell and bind to cereblon (**CRBN**), a substrate receptor component of the E3 ubiquitin ligase complex (CRL4-CRBN complex).
*   Binding induces a conformational change that recruits target proteins, most notably the zinc finger transcription factors **IKZF1 (Ikaros)** and **IKZF3 (Aiolos)**.
*   This interaction leads to the ubiquitination and subsequent proteasomal degradation of IKZF1 and IKZF3.
*   The destruction of these transcription factors causes G1 cell cycle arrest and [[apoptosis]] in multiple myeloma cells.

**2. Anti-Angiogenic Effects**
*   IMiDs inhibit the production and release of pro-angiogenic factors, significantly reducing the secretion of vascular endothelial growth factor (**VEGF**) and basic fibroblast growth factor (**bFGF**).
*   This starves the tumor by preventing the formation of new [[blood vessels]] (vasculogenesis).

**3. Immunomodulation**
*   IMiDs strongly stimulate T-cell proliferation and activation.
*   They enhance the production of Th1 cytokines, such as interleukin-2 (**IL-2**) and interferon-gamma (**IFN-Î³**).
*   This cytokine surge substantially increases both the proliferation and cytotoxic functionality of [[natural killer cells]] (**NK cells**).

**4. Tumor Microenvironment Alteration**
*   IMiDs inhibit the adhesion of multiple myeloma cells to bone marrow stromal cells.
*   They suppress the production of [[Cytokines|interleukin-6]] (**IL-6**) and inhibit NF-ÎºB signaling, which deprives the cancer cells of crucial survival and anti-apoptotic signals.

> [!warning] Diagram Alert
> Mechanism of action of Immunomodulatory Imides showing Cereblon binding leading to IKZF1 and IKZF3 ubiquitination and degradation, subsequent decrease in IL-6 and VEGF, and increased NK cell and T cell activity

---

### Therapeutic Indications

| Drug | Key Indications | Unique Features |
| :--- | :--- | :--- |
| **Thalidomide** | â€¢ [[Multiple myeloma]] (MM)<br>â€¢ [[Leprosy\|Erythema nodosum leprosum]] (ENL) / [[Lepra reaction]] | Historically notorious for causing phocomelia. Strong [[sedation]] and high rate of [[Inherited Peripheral Neuropathy\|peripheral neuropathy]]. |
| **Lenalidomide** | â€¢ Multiple myeloma<br>â€¢ Myelodysplastic syndromes (**MDS**), specifically with **deletion 5q**<br>â€¢ [[Mantle cell lymphoma]] | More potent than thalidomide. Less sedation/neuropathy, but causes profound myelosuppression. |
| **Pomalidomide** | â€¢ Relapsed/Refractory Multiple myeloma | Used primarily in patients who have failed therapy with lenalidomide and proteasome inhibitors (e.g., [[bortezomib]]). |

---

### Adverse Effects and Toxicity

The toxicity profile of IMiDs requires strict clinical monitoring. Because of their severe teratogenicity, their prescription and dispensing are tightly restricted through specialized Risk Evaluation and Mitigation Strategy (REMS program) protocols (e.g., *Thalomid REMS*).

*   **Teratogenicity:** Absolute contraindication in pregnancy. Causes **phocomelia** (severe shortening or absence of limbs) and other catastrophic birth defects.
*   **Thromboembolism:** Significant risk of [[deep vein thrombosis]] (**DVT**) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (**PE**). Patients typically require prophylactic anticoagulation (e.g., [[aspirin]], low-molecular-weight heparin, or [[Warfarin Sodium|warfarin]]) while taking these agents.
*   **Myelosuppression:** Primarily manifests as [[neutropenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]] (highest risk with lenalidomide and pomalidomide).
*   **Peripheral Neuropathy:** Mostly sensory and potentially irreversible (highest risk with thalidomide).
*   **Central Nervous System:** Sedation, somnolence, and fatigue (prominent with thalidomide).
*   **Gastrointestinal:** [[Constipation]] is a frequent complaint.

### Mnemonic for IMiD Toxicities
Remember **"PANTS"** to recall the major side effects of IMiDs:
*   **P**hocomelia (Teratogenicity)
*   **A**ngiogenesis inhibition (can impair wound healing)
*   **N**europathy (Peripheral neuropathy)
*   **T**hromboembolism (DVT / PE risk)
*   **S**edation and **S**uppression of bone marrow (Myelosuppression)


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
