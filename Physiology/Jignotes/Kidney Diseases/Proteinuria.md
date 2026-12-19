---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 397
---

# Proteinuria

### Definition and Normal Values
**Proteinuria** is defined as the presence of protein in the urine in amounts exceeding the normal physiological trace levels. 
*   **Normal Excretion:** A healthy individual excretes less than 150 mg (0.03 g) of protein per 24 hours. 
*   **Physiologic Proteins:** The trace proteins normally found in urine are derived from two principal sources:
    1.  Proteins that are filtered by the glomerulus but exceed the reabsorptive capacity of the proximal tubule.
    2.  **Tamm-Horsfall glycoprotein**, which is synthesized and secreted by the epithelial cells of the thick ascending limb of Henle's loop.

### Pathophysiology
Pathological proteinuria typically indicates kidney disease and is usually characterized by the predominance of **[[albumin]]** in the urine (often specifically referred to as **albuminuria**). The primary mechanism involves a defect in the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]].

*   **Increased Permeability:** Damage to the glomerular membrane significantly increases its permeability to large plasma proteins.
*   **Podocyte Injury:** Loss of normal podocyte structure, specifically the effacement (thinning and flattening) of the foot processes, compromises the filtration barrier.
*   **Slit Diaphragm Defects:** The slit diaphragm between podocyte foot processes is crucial for preventing protein leak. Alterations in its structural proteins lead to massive protein loss.

> [!warning] Diagram Alert
> Schematic diagram of the glomerular filtration barrier showing normal podocyte foot processes versus effaced foot processes in proteinuria

### Genetic Basis of Proteinuria
Mutations in several genes encoding slit diaphragm proteins or intracellular interacting proteins can lead to severe proteinuria and [[Acute renal failure|renal failure]]. 

| Protein         | Gene / Condition                            | Pathological Consequence                                              |
| :-------------- | :------------------------------------------ | :-------------------------------------------------------------------- |
| **Nephrin**     | *NPHS1* / Congenital nephrotic syndrome     | Abnormal or absent slit diaphragms causing massive proteinuria.       |
| **Podocin**     | *NPHS2*                                     | Causes autosomal recessive, steroid-resistant Nephrotic syndrome.     |
| **NEPH-1**      | Slit diaphragm component                    | Disruption leads to proteinuria and kidney disease.                   |
| **CD2-AP**      | Intracellular interacting protein           | Essential for normal podocyte structure; mutation causes proteinuria. |
| **α-Actinin 4** | *ACTN4* / Intracellular interacting protein | Essential for normal podocyte structure; mutation causes proteinuria. |

### Common Etiologies
Several acquired and systemic diseases profoundly alter the permeability of the glomerular capillaries, resulting in significant proteinuria:
*   **[[Glomerulonephritis#Chronic Glomerulonephritis|Chronic glomerulonephritis]]:** Primarily affects the glomeruli and greatly increases the permeability of the glomerular membrane.
*   **[[Amyloidosis]]:** Involves the deposition of an abnormal proteinoid substance in the walls of the blood vessels, seriously damaging the basement membrane of the glomeruli.
*   **Minimal-change nephrotic syndrome:** Associated with an abnormal immune response and increased T-cell cytokine secretion. This causes podocyte injury and increased permeability to lower molecular weight proteins like albumin, despite showing no major structural abnormality under light microscopy.
*   **Multiple Myeloma:** Characterized by **Bence-Jones proteinuria** (excessive excretion of free light chains).

> **Mnemonic:** Causes of massive proteinuria can be remembered as **MAC**:
> **M**inimal-change disease
> **A**myloidosis
> **C**hronic glomerulonephritis

### Clinical Consequences: The Nephrotic Syndrome
Severe proteinuria is the hallmark of **nephrotic syndrome**. The clinical cascade progresses as follows:
1.  **Massive Protein Loss:** Urinary protein loss exceeds the rate of hepatic plasma protein synthesis.
2.  **Hypoproteinemia / [[Plasma Proteins|Hypoalbuminemia]]:** Blood protein levels fall drastically.
3.  **Decreased Oncotic Pressure:** The loss of plasma proteins reduces the intravascular colloid osmotic pressure.
4.  **[[Edema]]:** Decreased oncotic pressure causes plasma volume to decline and fluid to shift into the interstitial spaces, resulting in generalized edema.

> [!warning] Diagram Alert
> Flowchart demonstrating the cascade from glomerular damage to proteinuria, hypoproteinemia, decreased oncotic pressure, and resulting generalized edema

### Clinical Evaluation
*   **Dipstick test:** A fast and inexpensive biochemical evaluation using reagent strips to visually detect the presence of protein in the urine.
*   **Protein-creatinine ratio:** Used to quantify the severity of protein loss in a urine sample.
*   **[[Proteinuria|Microalbuminuria]]:** A specific test to detect very small amounts of albumin in the urine, often serving as an early marker for diabetic or hypertensive nephropathy.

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
