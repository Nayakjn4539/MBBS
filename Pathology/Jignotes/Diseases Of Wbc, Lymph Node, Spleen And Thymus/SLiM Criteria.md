---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 463.21
Date: 2026-06-29
Time: 21:48
video link:
---
# SLiM Criteria (Multiple Myeloma)
Introduced by the International Myeloma Working Group (IMWG) in 2014, the **SLiM criteria** are independent validation biomarkers used to diagnose active multiple myeloma. 
A definitive diagnosis of multiple myeloma is established if a patient has **$\ge 10\%$ clonal bone marrow plasma cells** (or a biopsy-proven plasmacytoma) **AND** meets **any one** of the following three SLiM thresholds. These criteria allow clinicians to initiate treatment early, preventing future organ damage.

---
## The SLiM Thresholds

### 1. S — Sixty Percent Plasma Cells
* **Threshold:** Clonal bone marrow plasma cells **$\ge 60\%$**
* **Clinical Context:** A massive burden of clonal plasma cells in the marrow indicates a near-inevitable and rapid progression to symptomatic disease.

### 2. Li — Light Chain Ratio
* **Threshold:** Involved-to-uninvolved serum free light chain (sFLC) ratio **$\ge 100$**
* **Requirement:** The absolute level of the "involved" light chain (kappa or lambda) must be **$\ge 100 \text{ mg/L}$**.
* **Clinical Context:** A severe clonal imbalance between free light chain types indicates highly aggressive monoclonal protein production.

### 3. M — MRI Lesions
* **Threshold:** **$> 1$ focal lesion** on bone marrow Magnetic Resonance Imaging (MRI)
* **Requirement:** Each detected lesion must be at least **$5\text{ mm}$** in diameter.
* **Clinical Context:** Identifies early localized marrow infiltrates before macroscopic, irreversible osteolytic bone destruction occurs.

---

> [!IMPORTANT] Clinical Summary
> The presence of any single **SLiM** criterion transitions a patient's classification from asymptomatic Smoldering Multiple Myeloma (SMM) to active **Multiple Myeloma**, prompting immediate therapeutic intervention.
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
