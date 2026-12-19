---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 201
---

# Aβ2M related Amyloidosis

### Haemodialysis-Associated (Aβ2M) Amyloidosis

**Definition and Overview**
*   **Haemodialysis-associated amyloidosis** is a distinct form of systemic **[[amyloidosis]]** that develops as a complication in patients suffering from **[[chronic renal failure]]** who are on long-term **hemodialysis**.
*   The major biochemical fibril protein deposited in the tissues is **Aβ2M**, which is derived from the precursor protein **β2-microglobulin**.

**Pathogenesis**
The sequence of events leading to the deposition of **Aβ2M** amyloid is driven by impaired renal clearance and dialysis limitations:
1.  **β2-microglobulin** is a normal serum protein present in the body.
2.  In patients with end-stage **[[chronic kidney disease]]**, normal renal filtration is lost. 
3.  During long-term **hemodialysis**, the relatively large **β2-microglobulin** molecules cannot be effectively filtered through standard dialysis membranes.
4.  This inability to clear the protein leads to markedly high levels of **β2-microglobulin** accumulating in the serum.
5.  Over time, the accumulated **β2-microglobulin** misfolds, aggregates, and is deposited in the extracellular spaces of various tissues as insoluble **amyloid fibrils**.

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of Aβ2M amyloidosis starting from chronic renal failure, leading to elevated β2-microglobulin, and subsequent amyloid deposition in joints

**Clinical Features and Sites of Deposition**
Unlike other forms of systemic amyloidosis (such as AL or AA types) that predominantly target visceral organs like the kidneys, liver, or spleen, **Aβ2M amyloidosis** has a very strong predilection for the musculoskeletal system. 

*   **[[Carpal Tunnel Syndrome]]**: This is a classic and most prominent clinical manifestation. The amyloid deposits heavily in the **carpal ligament** of the wrist, resulting in marked compression of the **median nerve**.
*   **Articular and Periarticular Involvement**: Extensive amyloid deposition frequently occurs in the **synovium**, **joints**, and **tendon sheaths**.
*   **Skeletal Lesions**: The accumulation of **β2-microglobulin amyloid** in the skeletal system can contribute to the complex bony changes seen in **[[renal osteodystrophy]]**.

**Diagnostic Findings**
*   **Tissue Biopsy**: Histopathological examination of an affected tissue (such as the synovium or carpal ligament) is required to confirm the presence of **amyloid**.
*   **Congo Red Stain**: Under standard light microscopy, the amyloid deposits appear as an amorphous, eosinophilic, and homogeneous pink-red material.
*   **Polarizing Microscopy**: When the **Congo red**-stained tissue is viewed under polarized light, it characteristically exhibits **apple-green birefringence** due to the cross-β-pleated sheet configuration of the **amyloid fibrils**.
*   **Biochemical Typing**: Specific identification of the **Aβ2M** protein can be achieved to differentiate it from AL (primary) or AA (secondary) amyloidosis.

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
