---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 975
---

# Minocycline

### Classification and Overview
Minocycline is a second-generation tetracycline (semisynthetic) that functions as a broad-spectrum protein synthesis inhibitor. It exhibits a wide spectrum of activity against gram-positive bacteria, gram-negative bacteria, protozoa, spirochetes, mycobacteria, and atypical bacterial species. 

### Mechanism of Action
Like all [[tetracyclines]], minocycline is generally a bacteriostatic agent. 
*   It binds reversibly to the 30S ribosomal subunit of the bacterial ribosome.
*   This binding effectively blocks the attachment of aminoacyl-tRNA to the acceptor site (A-site) on the mRNA-ribosome complex.
*   As a result, the addition of new [[amino acids]] to the growing peptide chain is prevented, halting bacterial protein synthesis.

> [!warning] Diagram Alert
> Flowchart illustrating the bacterial translation process and the exact site where minocycline blocks the 30S subunit 'A' site.

### Pharmacokinetics (ADME)
Minocycline has an excellent pharmacokinetic profile, possessing the highest lipid solubility among the tetracyclines, which allows for extensive tissue penetration.

| Pharmacokinetic Parameter | Value/Description |
| :--- | :--- |
| **Oral Bioavailability** | 95-100% (Highest among tetracyclines). |
| **Protein Binding** | ~76%. |
| **[[Volume of Distribution]] (Vd)** | 1.3 Â± 0.2 L/kg. |
| **[[Cellular Metabolism\|Metabolism]]** | Cleared primarily by oxidative metabolism in the liver. |
| **Renal Excretion** | Only 11 Â± 2% is excreted unchanged in the urine (thus, it does not concentrate well in urine for treating [[Treatment of Urinary Tract Infections\|urinary tract infections]]). |
| **Half-life (tÂ½)** | 16 Â± 2 hours. |
| **Peak Concentration** | 2.3-3.5 Âµg/mL (reached 2-4 hours post-dose). |

### Clinical Indications
*   **[[Leprosy]] (Hansen's Disease):** Minocycline has highly useful activity against *[[Mycobacterium leprae]]* and is utilized in combination regimens to shorten the duration of leprosy treatment. The standard dose is 100 mg daily.
*   **[[Acne Vulgaris]]:** Commonly used as an oral treatment for severe or inflammatory acne.
*   **Chlamydia Infections:** Effective in managing various [[sexually transmitted diseases]] and genitourinary infections caused by *Chlamydia species*.

### Adverse Effects
Minocycline shares general class toxicities with other tetracyclines but has a unique predilection for the [[central nervous system]] due to its high lipophilicity.

*   **Vestibular Toxicity:** Minocycline causes the maximum vestibular toxicity among the tetracyclines, leading to dizziness, ataxia, [[vertigo]], and nausea.
*   **Gastrointestinal Disturbances:** Can cause [[esophagitis]] and direct mucosal irritation.
*   **Dental and Skeletal Effects:** Causes calcium binding, leading to teeth discoloration (yellowing) and bone growth inhibition in developing fetuses and young children.
*   **Dermatological Effects:** Photosensitivity (severe sunburns upon UV exposure).

> **Mnemonic for Tetracycline Class Side Effects:** 
> **Tetra PACKET**
> *   **P** - Photosensitivity
> *   **A** - [[Acute renal failure]] (Note: Doxycycline is safer in renal failure)
> *   **C** - Calcium binding (inhibits bone growth)
> *   **K** - [[Kidney]] injury (especially from expired drugs causing Fanconi syndrome)
> *   **E** - Esophagitis
> *   **T** - Teeth discoloration (Yellow) 

> **Mnemonic for MINOcycline Specifics:**
> *   **M** - *Mycobacterium leprae* (used for Leprosy)
> *   **I** - Inhibits 30S ribosome
> *   **N** - [[Examination of the Newborn#Nervous System|Nervous system]] side effects (Max vestibular toxicity)
> *   **O** - Oral bioavailability (~100%)

### Contraindications
*   **Pregnancy and Breastfeeding:** Completely contraindicated due to the risk of fetal bone deformities, teeth discoloration, and maternal [[Alcohol Toxicity|hepatotoxicity]].
*   **Pediatrics:** Should not be used in children under 8 years of age due to the risk of permanent enamel hypoplasia and slowing of skeletal development.
*   **Interactions:** Co-administration with antacids, dairy products, or iron supplements reduces absorption, although this effect is slightly less pronounced with minocycline compared to older generations.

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
