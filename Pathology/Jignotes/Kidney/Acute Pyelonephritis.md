---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 701
---

# Acute Pyelonephritis

**Definition and Overview**
Acute pyelonephritis is a form of [[tubulointerstitial nephritis]] characterized by suppurative inflammation involving the renal tubules, renal interstitium, and prominently the renal pelvis, typically due to a bacterial infection. 

**Etiology and Pathogenesis**
*   Most commonly caused by an ascending bacterial infection from the lower urinary tract.
*   The organisms are primarily Gram-negative bacteria from the normal intestinal flora, with [[Escherichia coli]] being the most common pathogen.
*   Hematogenous spread (e.g., from [[Sepsis|septicemia]] or [[infective endocarditis]]) is a less frequent route but can seed the kidneys directly.

> [!warning] Diagram Alert
> flowchart illustrating the ascending pathway of bacterial infection from the urethra to the bladder, up the ureters, and into the renal pelvis and kidney parenchyma

**Clinical Features**
The clinical presentation of acute pyelonephritis is typically dramatic and acute. Patients present with:
*   **Sudden onset** of symptoms.
*   [[Fever]] and malaise.
*   Back pain (specifically flank pain or costovertebral angle tenderness).

*Mnemonic for Clinical and Laboratory Findings:* **PYELO**
*   **P** - Pus cells (numerous WBCs in urine)
*   **Y** - Yellow abscesses on the renal surface
*   **E** - Escherichia coli (most common pathogen)
*   **L** - Leukocyte casts or WBC casts
*   **O** - Onset is sudden

**Morphology**
*   *Gross Pathology:* The affected kidneys may be unilaterally or bilaterally enlarged and swollen. The cortical surface and cut sections display small, yellowish microabscesses surrounded by hyperemic zones of inflammation.
*   *Microscopic Pathology:* The hallmark is widespread [[suppurative inflammation]] characterized by dense infiltrates of [[Leukocyte Classification#Neutrophils|neutrophils]] within the renal interstitium and renal tubules. The glomeruli are generally spared from the inflammatory process until very late or severe stages.

**Laboratory Diagnosis (Urinalysis)**
[[Urine examination]] is the cornerstone for diagnosing acute pyelonephritis. The typical findings include:
*   **[[Proteinuria]]:** Mild (0 to 1+ albumin).
*   **[[Hematuria]]:** 0 to few red blood cells (RBCs) per high power field (HPF).
*   **Pyuria:** Numerous [[Functions of Blood|white blood cells]] (WBCs/pus cells) per HPF, frequently aggregating as WBC clumps.
*   **Urinary Casts:** Presence of WBC casts and granular casts. Finding WBC casts strongly indicates that the inflammation originates directly in the kidney rather than the lower urinary tract.
*   **Other findings:** Presence of bacteria and a positive nitrite test.

> [!warning] Diagram Alert
> microscopic view of urine sediment showing numerous white blood cells, bacterial rods, and a characteristic wbc cast

**Complications**
If untreated, or in patients with predisposing conditions (e.g., [[diabetes mellitus]], urinary tract obstruction), severe complications can arise:
1.  **[[NSAID-Associated Nephropathy#Renal Papillary Necrosis|Renal Papillary Necrosis]] (Necrotising papillitis):** Coagulative necrosis of the renal papillae which presents with gross hematuria and flank pain.
2.  **Pyonephrosis:** Complete obstruction high in the urinary tract leading to the renal pelvis and calyces filling with pus.
3.  **Perinephric Abscess:** Extension of suppurative inflammation through the renal capsule into the surrounding perinephric fat.

**Comparison: Acute vs. Chronic Pyelonephritis**
The table below highlights the distinguishing features between the acute and chronic stages of the disease:

| Feature | Acute Pyelonephritis | [[Chronic Pyelonephritis]] |
| :--- | :--- | :--- |
| **Onset** | Sudden onset | Insidious (silent) onset |
| **Clinical Presentation** | Back pain, fever, and malaise | Progressive decline in [[Renal Function Tests\|renal function]] |
| **Pathologic Process** | Suppurative inflammation and microabscesses | Interstitial fibrosis, tubular atrophy, and pelvocalyceal deformity |
| **Characteristic Finding** | WBC casts in urine | Thyroidization of tubules (colloid-like casts) |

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
