---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 463.22
Date: 2026-06-29
Time: 23:07
video link:
---
# Consensus Criteria for Response in Minimal Residual Disease (MRD)

**Minimal Residual Disease (MRD)** refers to the persistence of a submicroscopic population of leukemic or tumor cells among a large population of normal cells following therapy. Even when patients appear to have achieved a complete remission under standard light microscopy, microscopic amounts of disease can remain. Tracking MRD is the single most important independent prognostic factor for predicting disease-free survival and overall survival, particularly in hematological malignancies.

## 1. Standard Terminology and Response Parameters

The assessment of MRD provides consensus definitions that allow clinicians to properly categorize the depth of a patient's remission and their subsequent risk of relapse.

| Terminology                                       | Clinical Definition                                                                                                                                                                            |
| :------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Complete Hematologic Remission (CHR)**          | Leukemic cells are not detectable by light microscopy. There are $< 5\%$ blast cells present in the Bone Marrow (BM).                                                                          |
| **Complete Molecular Remission / MRD Negativity** | Patient is in complete remission and MRD is not detectable. The threshold is $\le 0.01\%$ (which equates to 1 leukemia cell in 10,000 normal BM cells).                                        |
| **Molecular Failure / MRD Positivity**            | The patient has achieved complete hematologic remission but is NOT in molecular complete remission. MRD levels remain at $\ge 0.01\%$.                                                         |
| **Molecular Relapse / MRD Positivity**            | The patient is still in complete hematologic remission (leukemic blast cells in BM $< 5\%$) and _previously had_ a molecular complete remission, but now shows detectable MRD at $\ge 0.01\%$. |
| **Hematologic Relapse**                           | The presence of $> 5\%$ blast cells in the BM or peripheral blood.                                                                                                                             |

## 2. Detection Modalities

Because leukemic cells in MRD fall below the detection threshold of conventional light microscopy, advanced, highly sensitive laboratory techniques are required.

- **Multiparameter Flow Cytometry:** Identifies leukemia-specific aberrant immunophenotypes.
- **Polymerase Chain Reaction (PCR):** Real-time quantitative PCR evaluates leukemia-specific rearranged immunoglobulin/T-cell receptor sequences or chromosomal fusion genes (e.g., _BCR-ABL_, _MLL-AF4_).
- **Next-Generation Sequencing (NGS) and Digital Droplet PCR (ddPCR):** Pushes the limits of sensitivity even further, allowing detection down to limits of $10^{-5}$ or $10^{-6}$.

$$ \text{Standard MRD Limit} = \frac{\text{1 Malignant Cell}}{\text{10,000 Normal Cells}} = 0.01\% $$

## 3. Disease-Specific Implications

### A. Acute Lymphoblastic Leukemia (ALL)

MRD status is the primary driver for risk stratification and consolidation therapy decisions in ALL.

- Patients achieving molecular complete remission after induction therapy have a disease-free survival rate of approximately $70\%$, compared to $< 40\%$ for those who remain MRD positive.
- Patients facing _molecular failure_ (MRD positivity) post-induction typically require targeted therapy to decrease the tumor load, followed by allogeneic stem cell transplantation.

### B. Acute Myeloid Leukemia (AML)

In the context of AML, MRD tracking closely predicts the likelihood of relapse.

- An MRD of $< 5%$ (specifically achieving $\le 0.01%$) signifies true hematological remission.
- Remaining $\ge 0.01%$ blasts in the marrow classifies the disease as refractory AML, carrying a very poor prognosis and high mortality without intensified intervention.

### C. Multiple Myeloma (MM)

The consensus goals in Multiple Myeloma have shifted due to better therapeutic agents, pushing the required threshold of MRD detection even deeper.

- **Deep Detection:** Sequencing or multicolor flow cytometry is now utilized to detect the presence of just _one myeloma cell in a million normal cells_.
- **Prognostic Value:** Reaching an absence of MRD at this extreme sensitivity is an independent predictor for both prolonged progression-free survival and overall survival.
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
