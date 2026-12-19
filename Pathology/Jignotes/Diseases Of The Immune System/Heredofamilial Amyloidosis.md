---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 196
---

# Heredofamilial Amyloidosis

### Definition and Overview
Heredofamilial amyloidosis constitutes a heterogeneous group of rare, inherited disorders characterized by the extracellular deposition of abnormal misfolded proteins (amyloid) in various organs. These disorders are genetically determined and usually exhibit a specific geographic or ethnic distribution.

### Major Types of Heredofamilial Amyloidosis

#### 1. Familial Mediterranean Fever (FMF)
*   **Genetics and Inheritance:** It is an autosomal recessive disorder.
*   **Pathogenesis:** Caused by mutations in the MEFV gene which encodes a protein called pyrin. This defect leads to the overproduction of [[Cytokines|interleukin-1]] (IL-1), resulting in chronic inflammation and persistently high levels of serum amyloid associated protein (SAA).
*   **Amyloid Protein:** The deposited fibril protein is the **AA protein** (Amyloid Associated protein).
*   **Epidemiology:** Predominantly affects individuals of Mediterranean origin, including Ashkenazi Jews, Sephardic Jews, Armenians, and Arabs.
*   **Clinical Features:** 
    *   Characterized by recurrent attacks of fever.
    *   Inflammation of serosal surfaces causing [[peritonitis]], pleuritis, and synovitis.
*   **Organ Involvement:** Widespread [[amyloidosis]] involving the kidneys, [[blood vessels]], [[spleen]], and respiratory tract. Liver involvement occurs rarely. The most common cause of mortality in these patients is [[Acute renal failure|renal failure]] due to massive glomerular amyloid deposition.

*Mnemonic:* **FMF**
**F** – [[Fever]] (recurrent)
**M** – Mediterranean descent / Mutant pyrin / MEFV gene
**F** – Fibrils of AA protein / Fatal renal failure

#### 2. Familial Amyloidotic Polyneuropathies (FAP)
*   **Genetics and Inheritance:** These are typically [[autosomal dominant disorders]].
*   **Amyloid Protein:** The deposited amyloid is **ATTR** (mutant transthyretin). Transthyretin is a normal serum protein that transports [[thyroxine]] and retinol. In FAP, a genetic mutation causes it to misfold and aggregate into insoluble fibrils.
*   **Organ Involvement:** Amyloid predominantly deposits in the peripheral nerves and autonomic nerves.
*   **Clinical Features:** Patients present with progressive sensorimotor and autonomic neuropathy. The [[heart]] can also be involved, leading to [[restrictive cardiomyopathy]], conduction disturbances, or [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].

#### 3. Other Rare Hereditary Forms
Other extremely rare forms of heredofamilial amyloidosis involve mutations in various normal proteins. These include:
*   **AApoAI** (Mutant apolipoprotein A-I)
*   **AGel** (Mutant gelsolin)
*   **ALys** (Mutant lysozyme)
*   **AFib** (Mutant [[fibrinogen]])
*   **ACys** (Mutant cystatin C)

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup for heredofamilial amyloidosis including genetic testing, clinical presentation, and tissue biopsy with Congo red stain

### Diagnostic Evaluation
*   **Tissue Biopsy:** Demonstration of amyloid deposits in affected tissues (e.g., kidney biopsy, sural nerve biopsy, rectal biopsy, or abdominal fat pad aspirate) is confirmatory.
*   **Staining:** Under ordinary light microscopy, the deposits stain pink-red with **Congo red stain**.
*   **Polarizing Microscopy:** When viewed under polarized light, the Congo red-stained amyloid exhibits a characteristic **apple-green birefringence** due to its cross-β-pleated sheet configuration.
*   **[[Molecular Diagnostics|Genetic testing]]:** Used to identify specific gene mutations (e.g., *MEFV* for FMF or *TTR* for FAP) to confirm the hereditary nature of the disease.

### Comparison Table: FMF vs. FAP

| Feature | Familial Mediterranean Fever | Familial Amyloidotic Polyneuropathies |
| :--- | :--- | :--- |
| **Inheritance Pattern** | [[Autosomal recessive]] | [[Autosomal dominant]] |
| **Defective Gene/Protein** | MEFV gene (mutant pyrin) | Mutated *TTR* gene (mutant transthyretin) |
| **Fibril Type** | AA protein | ATTR protein |
| **Major Organs Involved** | Kidneys, spleen, serosal surfaces | Peripheral nerves, autonomic nerves, heart |
| **Classic Presentation** | Recurrent fever, serositis, [[Diabetic Nephropathy\|nephropathy]] | Sensorimotor neuropathy, autonomic dysfunction |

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
