---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 726
---

# Multicystic Renal Dysplasia

The provided sources classify multicystic renal dysplasia as one of the primary cystic lesions of the kidney. *Please note: The detailed pathological mechanisms, morphological features, and clinical correlations provided below are drawn from outside medical knowledge to provide a complete exam-ready response, and you may want to independently verify this information.*

#### Overview and Etiopathogenesis
Multicystic renal dysplasia (MCDK) is a severe, non-inherited developmental anomaly of the kidney. It is characterized by the replacement of normal renal parenchyma with multiple cysts of varying sizes and the presence of abnormally developed (dysplastic) tissues.
*   **Etiology:** Most cases are sporadic and represent a developmental abnormality rather than a genetic ciliopathy (which distinguishes it from [[polycystic kidney disease]]).
*   **Pathogenesis:** Results from an abnormal interaction between the ureteric bud and the metanephric mesenchyme during early [[Hyaluronic acid|embryogenesis]]. 
*   **Obstruction Link:** The condition is often highly associated with early urinary tract obstruction, such as ureteral atresia or severe pelviureteric junction obstruction.

> [!warning] Diagram Alert
> flowchart showing the abnormal interaction between ureteric bud and metanephric mesenchyme leading to cyst formation and dysplastic tissue

#### Morphological Features

**Table: Pathomorphological Features of Multicystic Renal Dysplasia**

| Feature | Characteristics |
| :--- | :--- |
| **Gross Appearance** | Enlarged, irregular mass grossly resembling a "bunch of grapes".<br> Total loss of the normal reniform shape.<br> Multiple cysts ranging from millimeters to centimeters, filled with clear fluid.<br> Normal renal parenchyma is virtually absent.<br> Often associated with ureteral atresia or hypoplasia. |
| **Microscopic Findings** | Cysts are lined by flattened to cuboidal [[Simple diffusion\|epithelial cells]].<br> Presence of **dysplastic elements** is the diagnostic hallmark.<br> Characteristic histological findings include islands of cartilage, immature mesenchyme, and primitive collecting ducts.<br> Few to no normal glomeruli or functional nephrons are observed. |

#### Clinical Presentation and Complications
*   **Presentation:** It is the most common cause of an abdominal mass in newborns. It is frequently discovered incidentally on routine prenatal [[ultrasonography]].
*   **Laterality:** Typically unilateral. If it occurs bilaterally, it leads to severe [[oligohydramnios]], resulting in [[Agenesis of Kidneys#Potter Sequence|Potter sequence]] (characterized by pulmonary hypoplasia, typical abnormal facies, and limb deformities), which is generally incompatible with life.
*   **Prognosis:** The unilateral form has an excellent prognosis. The affected dysplastic kidney often undergoes spontaneous involution and shrinks over time, leaving the patient with a single, normally functioning contralateral kidney.
*   **Associations:** The contralateral "normal" kidney frequently harbors anomalies, most notably vesicoureteral reflux (VUR) or ureteropelvic junction obstruction. 

#### Mnemonic
To easily remember the key features of this condition for your exams, use the acronym **MCDK**:
*   **M** - **M**ass in abdomen (most common in newborns) / **M**esenchyme (immature)
*   **C** - **C**artilage islands (the hallmark histological feature)
*   **D** - **D**ysplastic tissue (sporadic developmental defect, *not* inherited like PKD)
*   **K** - **K**idney unilaterally affected (usually undergoes spontaneous involution)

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
