---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 13
---

# Tzanck Smear

**Overview**
The Tzanck smear is a rapid, bedside cytodiagnostic technique used primarily to evaluate fluid-filled cutaneous lesions, such as a vesicle or a bulla. It is highly useful in confirming the clinical diagnosis of specific viral infections and autoimmune blistering disorders by identifying characteristic cellular changes directly from the lesion site.

**Procedure**
The diagnostic accuracy of the Tzanck smear depends heavily on the proper collection of the sample. The step-by-step methodology is as follows:
1. **Selection:** Choose a fresh, intact blister or vesicle. Acute, vesicular lesions yield the best results; crusted, eroded, or older lesions are far less reliable.
2. **De-roofing:** Carefully rupture the lesion and detach the blister roof.
3. **Scraping:** Gently scrape the floor (base) of the erosion using a scalpel blade to collect cellular material.
4. **Smearing:** Transfer the collected fluid and scraped material onto a glass slide and spread it evenly to create a smear.
5. **Fixation and Staining:** Fix the slide and stain it. The most commonly used stain is the Giemsa stain, but Wright's stain or toluidine blue can also be utilized.
6. **Microscopy:** After allowing the slide to dry, examine the smear under the microscope (typically using oil immersion) to identify diagnostic cells.

> [!warning] Diagram Alert
> step-by-step flowchart of the tzanck smear procedure from blister selection to microscopic examination

**Key Microscopic Findings**

| Microscopic Finding | Diagnostic Significance | Target Disease / Organism |
| :--- | :--- | :--- |
| **Acantholytic cells** (Tzanck cells) | Indicates intraepidermal loss of cohesion | Pemphigus group ([[pemphigus vulgaris]], [[pemphigus foliaceus]]) |
| **Multinucleated giant cells** | Indicates viral cytopathic effect | [[Herpes simplex virus]] (HSV-1, HSV-2), [[Varicella-zoster virus]] (VZV) |
| **[[Eosinophil Structure and Function\|Eosinophils]]** (without acanthocytes) | Suggests subepidermal blistering | [[Bullous pemphigoid]] |
| **[[Leukocyte Classification#Neutrophils\|Neutrophils]]** | Suggests subepidermal blistering with neutrophilic infiltrate | [[Dermatitis herpetiformis]] |

**Detailed Cellular Characteristics**

*   **Acantholytic cells (Tzanck cells):**
    *   Typically seen in pemphigus vulgaris and other pemphigus variants.
    *   These are degenerating, large prickle cells that have become rounded due to the loss of intercellular bridges (acantholysis).
    *   They possess a large basophilic nucleus that occupies nearly 7/8th of the cell, often containing 3 to 4 nucleoli.
    *   The cytoplasm is condensed around the nucleus, appearing as a mildly eosinophilic rim, while the cell wall exhibits a deeply staining basophilic outline.
*   **Multinucleated giant cells:**
    *   Seen in infections caused by the Herpesvirus group (HSV and VZV).
    *   These epithelial cells contain multiple nuclei that are characteristically molded or fit together tightly like pieces of a puzzle.
    *   *Note:* The Tzanck smear is non-specific regarding the exact viral type, as it cannot distinguish between Herpes simplex virus and Varicella-zoster virus.

> [!warning] Diagram Alert
> illustration comparing the microscopic appearance of an acantholytic cell vs a multinucleated giant cell

**Clinical Advantages and Limitations**

*   **Advantages:** It is an inexpensive, rapid, outpatient/office procedure that provides immediate diagnostic clues for critical and potentially life-threatening blistering diseases.
*   **Limitations:**
    *   Its success and accuracy (ranging from 60–90% for HSV) depend heavily on the skill of the examiner and the age of the lesion.
    *   False-positive rates range from 3–13%.
    *   It cannot differentiate between HSV-1, HSV-2, and VZV. In contrast, tests like Direct fluorescent antibody (DFA) testing, viral culture, or [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) are much more sensitive and specific for virus typing.

**Mnemonic for Tzanck Smear Findings**
To easily remember the core findings, use the mnemonic: **"Tzanck Heavens, P.A. Passed M.D."**
*   **H**erpes = **M**ultinucleated giant cells (**M**)
*   **P**emphigus = **A**cantholytic cells (**A**)
*   **D**ermatitis herpetiformis/Pemphigoid = **N**eutrophils/Eosinophils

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
