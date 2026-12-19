---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 692
---

# Fibrillary Glomerulonephritis

Information specifically detailing **Fibrillary Glomerulonephritis** is currently unavailable in the provided reference materials. 

However, since evaluating fibrillar deposits in the kidney is a critical and high-yield pathology topic, below are comprehensive exam-ready notes on **Renal Amyloidosis**, which serves as the primary morphological differential diagnosis for fibrillar glomerular deposits based on the provided sources.

### Related Topic: Renal Amyloidosis 

#### Pathogenesis and Biochemical Nature
*   **[[Amyloidosis]]** is a disorder characterized by the extracellular deposition of a fibrillar proteinaceous substance called **Amyloid**.
*   Despite having variable biochemical compositions, these deposits share a common morphological appearance and physical structure.
*   The physical structure consists of non-branching fibrils (7.5 to 10 nm in width) that wind together to form a distinctive cross-β-pleated sheet configuration.
*   The major biochemical types of amyloid that frequently involve the **Kidney** include:
    *   **AL Amyloid** (Amyloid Light Chain): Associated with primary systemic amyloidosis and plasma cell dyscrasias, such as **[[Multiple Myeloma]]**.
    *   **AA Amyloid** (Amyloid-Associated protein): Associated with secondary (reactive) systemic amyloidosis resulting from chronic inflammation or specific cancers.
    *   **Aβ2M Amyloid** (Amyloid β2-microglobulin): Associated with **[[Chronic Renal Failure]]** and patients on long-term haemodialysis.

#### Morphological Features
*   **Gross Appearance:** 
    *   The affected kidneys are usually enlarged, pale, and rubbery.
    *   The sectioned surface shows a firm, waxy, and translucent parenchyma with a loss of normal cortico-medullary distinction.
*   **Microscopic Appearance (Light Microscopy):**
    *   On routine H&E staining, the deposits appear as extracellular, homogeneous, structureless, and eosinophilic hyaline material.
    *   The amyloid massively accumulates in the **Glomerulus**, progressively expanding and eventually obliterating the normal glomerular architecture.
    *   Deposits are also prominently seen in the walls of renal blood vessels and along the interstitium.

> [!warning] Diagram Alert
> ultrastructure of amyloid fibrils showing non-branching continuous fibers and the characteristic cross-beta-pleated sheet configuration

#### Special Stains and Laboratory Diagnosis
Establishing a definitive diagnosis requires specialized staining to confirm the fibrillar nature of the deposits:
*   **Congo Red Stain:** This is the confirmatory stain. All types of amyloid have an affinity for Congo red, appearing pink-red under standard light microscopy.
*   **Polarizing Microscopy:** When the Congo red-stained section is viewed under polarized light, the amyloid characteristically displays **apple-green birefringence**. This optical property is a direct result of the cross-β-pleated sheet configuration of the fibrils.
*   **Differentiation of AL and AA Types:** 
    *   After treating the tissue section with permanganate or trypsin, primary amyloid (**AL Amyloid**) retains its Congo red positivity (congophilia).
    *   In contrast, secondary amyloid (**AA Amyloid**) loses its congophilia and turns negative.

*Mnemonic:* To remember the classical stain and microscopy finding for amyloid, think **C**arrots and **A**pples: **C**ongo Red gives **A**pple-green birefringence. 

#### Clinical Manifestations
*   Patients with heavy glomerular deposition typically present with marked **[[Proteinuria]]**, which often progresses to full-blown **[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]**.
*   The progressive obliteration of the glomeruli leads to a decline in the glomerular filtration rate, culminating in **Chronic Renal Failure** and uraemia.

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
