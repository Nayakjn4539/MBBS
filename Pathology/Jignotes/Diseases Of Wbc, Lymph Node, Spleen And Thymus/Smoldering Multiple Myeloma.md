---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 463.2
Date: 2026-06-29
Time: 18:33
video link:
---
# Smoldering Multiple Myeloma (SMM)
Smoldering multiple myeloma (SMM), also known as asymptomatic myeloma, is a premalignant, clonal plasma cell disorder. It defines a transitional middle ground between Monoclonal Gammopathy of Undetermined Significance (MGUS) and active, symptomatic Multiple Myeloma (MM).

## Diagnostic Criteria
To accurately diagnose SMM, specific clinical and laboratory parameters must be met. The diagnosis requires the presence of prominent disease markers without any associated end-organ damage or amyloidosis.

| Parameter            | Diagnostic Requirement                                                                                                  |
| :------------------- | :---------------------------------------------------------------------------------------------------------------------- |
| **M-Protein Levels** | Serum monoclonal protein (IgG or IgA) $\ge 30$ g/L (3 g/dL) **OR** Urinary monoclonal protein $\ge 500$ mg per 24 hours |
| **Bone Marrow**      | Clonal bone marrow plasma cells between 10 and 60 percent                                                               |
| **Organ Damage**     | **Absence** of myeloma-defining events (MDEs) or amyloidosis                                                            |

## Clinical Features
- **Asymptomatic presentation:** By definition, patients with SMM do not exhibit any clinical symptoms of active multiple myeloma.
- **Lack of organ damage:** There are no osteolytic bone lesions, no anemia, and no renal failure associated with the disease.

> **Mnemonic:** Remember the diagnostic markers of SMM with **S-M-M**: **S** - **S**erum M protein $\ge 3$ g/dL **M** - **M**arrow plasma cells 10 to 60 percent **M** - **M**issing CRAB symptoms (asymptomatic)

## Disease Course and Progression Risk

Although SMM remains stable for many years in some patients, it carries a significant risk of progression to active multiple myeloma.

- The overall progression rate is approximately 10 to 20 percent per year initially.
- About 75 percent of patients will eventually progress to multiple myeloma over a 15-year period.

[[diagram alert: Flowchart illustrating the clinical progression from normal plasma cells to MGUS, then to Smoldering Multiple Myeloma, and finally to active Multiple Myeloma, highlighting the diagnostic criteria and cell percentages at each transition phase]]

### Risk Stratification for Progression

Not all SMM patients share the same risk of progression, and identifying high-risk patients is critical for appropriate monitoring. Three primary features predict a significantly higher risk of progression from SMM to active disease:

1. **Bone Marrow Plasmacytosis:** Greater than 10 percent.
2. **Serum M Protein:** Greater than 30 g/L (3 g/dL).
3. **Free Light Chain Ratio:** Abnormal kappa/lambda ratio.

|Number of Risk Features Present|5-Year Progression Risk|Risk Category|
|:--|:--|:--|
|1 Feature|25 percent|Low-to-Intermediate Risk SMM|
|All 3 Features|76 percent|High-Risk SMM|

## Management and Follow-up

Because the disease is completely asymptomatic, the management approach differs significantly from that of active multiple myeloma.

- **Watch and Wait:** The standard of care for stable, asymptomatic SMM does not require immediate treatment.
- **Lifelong Follow-up:** Patients require regular, lifelong clinical and laboratory monitoring to immediately identify any transition to active multiple myeloma.
- **Treatment Indications:** Specific antitumor therapy is strictly reserved for when myeloma-defining events (end-organ damage) become identifiable.
- **High-Risk SMM Exceptions:** In cases of high-risk SMM, early therapeutic intervention with agents like lenalidomide and dexamethasone may be utilized to prevent progression to active multiple myeloma.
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
