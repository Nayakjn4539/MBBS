---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 202
---

# ATTR related Amyloidosis

# ATTR Amyloidosis

[[Amyloidosis]] is a group of disorders characterized by the extracellular deposition of misfolded, fibrillar proteins. **ATTR amyloidosis** is a specific biochemical form where the amyloid fibrils are composed of Transthyretin (TTR).

### Biochemistry and Pathogenesis
*   **Transthyretin (TTR):** Normally, this is a serum protein synthesized primarily in the liver that functions to bind and transport [[thyroxine]] and retinol (Vitamin A).
*   **Mechanism of Fibrillogenesis:** Native TTR can undergo conformational changes (misfolding) due to genetic mutations or the natural aging process. These misfolded proteins aggregate into insoluble beta-pleated sheets, which deposit in the extracellular spaces of various tissues, causing pressure atrophy and cellular injury. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of ATTR amyloidosis from normal transthyretin synthesis to protein misfolding, fibril formation, and extracellular tissue deposition

---

### Clinical Subtypes of ATTR Amyloidosis
There are two major clinicopathological categories of ATTR amyloidosis based on whether the precursor protein is structurally normal or mutated. 

#### 1. Senile Systemic Amyloidosis (Senile Cardiac Amyloidosis)
*   **Precursor Protein:** Structurally normal (wild-type) Transthyretin.
*   **Pathogenesis:** Age-related protein misfolding and aggregation. 
*   **Epidemiology:** Predominantly affects the elderly (typically >70 years of age). 
*   **Organ Involvement:** Principally involves the [[heart]]. Deposits begin as focal subendocardial accumulations and expand within the myocardium between the muscle fibers.
*   **Clinical Presentation:** Frequently presents as [[restrictive cardiomyopathy]], congestive heart failure, or [[cardiac arrhythmias]] (due to deposition in the conduction system).

#### 2. [[Familial Amyloid Polyneuropathies]] (FAP)
*   **Precursor Protein:** Mutant Transthyretin (mutant ATTR). Over 100 different mutations in the TTR gene have been identified.
*   **Inheritance:** Autosomal dominant.
*   **Organ Involvement:** Widespread, but heavily involves peripheral nerves, autonomic nerves, and the heart.
*   **Clinical Presentation:** Patients present at a younger age compared to the senile form. Manifests with progressive sensorimotor [[Inherited Peripheral Neuropathy|peripheral neuropathy]] and autonomic dysfunction, alongside cardiac manifestations.

| Feature | Senile Systemic Amyloidosis | Familial Amyloid Polyneuropathies |
| :--- | :--- | :--- |
| **Protein Type** | Normal (Wild-type) ATTR | Mutant ATTR |
| **Aetiology** | Aging | Genetic mutation (Autosomal dominant) |
| **Age of Onset** | Elderly (>70 years) | Variable, often younger adults/middle-aged |
| **Major Target Organs**| Primarily Heart | Peripheral Nerves, Autonomic Nerves, Heart |
| **Clinical Hallmarks** | Restrictive cardiomyopathy, [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]] | Sensorimotor neuropathy, autonomic dysfunction |

---

### Morphology and Histopathology

*   **Gross Appearance:** The affected organs (e.g., heart) may be enlarged, firm, and rubbery. The cut surface often has a characteristic waxy or pale appearance. 
*   **Light Microscopy:** Amyloid appears as an amorphous, eosinophilic, hyaline extracellular substance that compresses adjacent parenchymal cells.
*   **Special Staining:** 
    *   **Congo red stain:** Imparts a pink or red color to the amyloid deposits under ordinary light.
    *   **Polarizing microscopy:** When Congo red-stained tissue is viewed under polarized light, it displays a highly characteristic, pathognomonic **apple-green birefringence**. This is due to the cross-beta-pleated sheet configuration of the amyloid fibrils.
*   **Electron Microscopy:** Reveals non-branching fibrils of indefinite length and 7.5 to 10 nm in diameter.

> [!warning] Diagram Alert
> Microscopic view comparing H&E stained amyloid (amorphous pink material) and Congo-red stained amyloid under polarized light exhibiting apple-green birefringence

---

### Diagnosis

Diagnosis requires demonstrating the presence of amyloid in tissue and identifying the specific biochemical type (ATTR).
1.  **Tissue Biopsy:** 
    *   **Abdominal fat pad aspirate** or **rectal biopsy** are common, low-risk initial screening sites for systemic amyloidosis. 
    *   If localized symptoms predominate, a specific organ biopsy may be required (e.g., **endomyocardial biopsy** for cardiac involvement or **sural nerve biopsy** for neuropathy).
2.  **Staining:** Confirmation of amyloid via Congo red stain with apple-green birefringence.
3.  **Protein Typing:** Differentiation of ATTR from AL (light chain) or AA (reactive) amyloidosis is critical because treatments differ drastically.
    *   **[[Immunohistochemistry]]** or **[[immunofluorescence]]** using specific antibodies against transthyretin.
    *   **Mass spectrometry** or **proteomics** for definitive protein identification.
4.  **Genetic Testing:** Genetic sequencing of the TTR gene is performed to distinguish between wild-type (senile) and mutant (heredofamilial) ATTR.

---

### Funny & Easy to Remember Mnemonic
To remember the key features of ATTR Amyloidosis, remember the acronym **ATTR**:
*   **A** - **A**ging (Wild-type) or **A**bnormal/Mutant (Familial)
*   **T** - **T**ransthyretin (The precursor protein)
*   **T** - **T**issue affected: Heart & Nerves
*   **R** - **R**estrictive cardiomyopathy & **R**ed with Congo stain (Apple-green under polarized light)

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
