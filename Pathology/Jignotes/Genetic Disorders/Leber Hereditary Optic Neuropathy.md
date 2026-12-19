---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 124
Date: 2026-09-07
Time: 08:29
video link:
---

# Leber Hereditary Optic Neuropathy

### Leber Hereditary Optic Neuropathy (LHON)

Leber hereditary optic neuropathy (LHON) is a prototypic neurodegenerative disease that serves as a classic model for mitochondrial disorders. It is characterized by progressive visual impairment and variable systemic manifestations due to underlying defects in cellular energy production.

#### Genetics and Inheritance
The genetic basis of Leber hereditary optic neuropathy is rooted in mutations affecting the mitochondrial genome. 
*   **Inheritance Pattern:** It follows a strict pattern of [[mitochondrial inheritance]]. 
*   **Transmission:** It exhibits exclusive maternal inheritance. An affected mother transmits the mutated genes to *all* of her offspring (both sons and daughters), whereas an affected father does not transmit the genetic defect to any of his children.
*   **Genetic Mutation:** The disease is caused by point mutations in the [[mitochondrial DNA]] (mtDNA).
*   **Variable Expressivity:** The severity and clinical expression of the disease are heavily influenced by heteroplasmy, which is the coexistence of both normal and mutated mitochondrial DNA within the same cell or tissue.

> [!warning] Diagram Alert
> pedigree chart showing a typical mitochondrial maternal inheritance pattern where an affected female transmits the trait to all her offspring while an affected male transmits it to none

#### Pathogenesis
The core pathophysiologic mechanism in LHON involves cellular energy failure.
*   **Metabolic Defect:** The mutations in the mitochondrial DNA specifically code for abnormal enzymes involved in the oxidative phosphorylation pathway.
*   **Organ Susceptibility:** Tissues that possess a high metabolic rate and are heavily dependent on [[Oxidative Phosphorylation|oxidative phosphorylation]] for ATP generation are the most severely impacted. 
*   **Target Organs:** The most vulnerable structures include the [[central nervous system]] (CNS), the eye, skeletal muscle, [[cardiac muscle]], the liver, and the [[kidney]].

#### Clinical Manifestations
Because the eye and the central nervous system are highly dependent on mitochondrial energy, the clinical presentation is predominantly neurological and ophthalmological.
1.  **Ophthalmologic Findings:** The hallmark feature of LHON is the bilateral loss of central vision. 
2.  **Cardiovascular Findings:** Patients frequently exhibit cardiac conduction defects.
3.  **Neurological Findings:** A variety of other neurological aberrations can manifest as the neurodegenerative disease progresses.

#### Other Associated Mitochondrial Disorders
While LHON is a prototype, it is important to recognize other key diseases that share the same mitochondrial inheritance and heteroplasmy characteristics.
*   **MELAS** (mitochondrial encephalopathy, lactic acidosis, stroke-like episodes).
*   **Leigh syndrome**.
*   **NARP syndrome** (Neurogenic ataxia and retinitis pigmentosa).
*   **CPEO** (Chronic progressive external ophthalmoplegia).

#### Table: Key Features of Mitochondrial Inheritance

| Feature | Description |
| :--- | :--- |
| **Mode of Transmission** | Exclusive maternal inheritance. |
| **Affected Offspring** | All children (males and females) of an affected mother inherit the mutation. |
| **Male Transmission** | Affected males do not transmit the disease to their offspring. |
| **Cellular Basis** | Driven by mutations in the mitochondrial DNA. |
| **Clinical Variability** | Dictated by the degree of heteroplasmy within the patient's cells. |

#### Mnemonic for Mitochondrial Disorders
To easily remember the defining traits of mitochondrial diseases like LHON, use the mnemonic **MITO**:
*   **M** – **M**aternal inheritance strictly.
*   **I** – **I**mpaired oxidative phosphorylation pathway.
*   **T** – **T**ransmitted to all offspring of an affected female.
*   **O** – **O**ptic neuropathy (central vision loss) is a classic presentation.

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
