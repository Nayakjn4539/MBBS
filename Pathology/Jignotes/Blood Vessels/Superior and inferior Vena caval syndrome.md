---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 382
---

# Superior and inferior Vena caval syndrome

# Superior Vena Caval Syndrome

### Aetiopathogenesis
Superior vena caval syndrome (SVCS) occurs primarily due to the obstruction, compression, or invasion of the superior vena cava by a space-occupying lesion. 
*   **Most Common Causes:** It is usually caused by a neoplasm.
*   **Specific Tumours:** The most frequently implicated malignancies are bronchogenic carcinoma and mediastinal lymphoma.

### Clinical Manifestations
The obstruction of venous drainage from the upper body leads to a distinct set of clinical signs:
*   **Venous Engorgement:** Prominent dilatation of the veins of the head, neck, and arms.
*   **Discolouration:** Patients classically present with dusky cyanosis in the affected upper body regions.
*   **Respiratory Symptoms:** The expanding mass or the engorged vessels can compress adjacent pulmonary vessels and airways, leading to [[Respiratory distress syndrome|respiratory distress]].

---


### Aetiopathogenesis
Inferior vena caval syndrome (IVCS) results from the obstruction of the inferior vena cava (IVC). 
*   **Tumour Extension:** Many neoplasms show a striking propensity to grow directly into the venous system and extend upwards into the IVC. 
*   **Specific Tumours:** It is characteristically associated with [[hepatocellular carcinoma]] and [[renal cell carcinoma]].
*   **Cardiac Extension:** In severe cases, the intravascular tumour mass may extend continuously all the way into the right atrium of the [[heart]].

### Clinical Manifestations
The obstruction of venous return from the lower half of the body produces:
*   **Lower Extremity Changes:** Marked oedema of the legs.
*   **Abdominal Wall Changes:** Distension of the superficial collateral veins of the lower abdomen as blood seeks alternative routes back to the heart.
*   **Renal Involvement:** Massive [[proteinuria]] often occurs, which is specifically driven by the obstruction or involvement of the renal vein.

> [!warning] Diagram Alert
> Illustration comparing the obstructed venous drainage pathways and characteristic clinical signs in superior versus inferior vena caval syndromes

---

### Summary Comparison Table

| Feature | Superior Vena Caval Syndrome | Inferior Vena Caval Syndrome |
| :--- | :--- | :--- |
| **Primary Vessel Affected** | Superior vena cava | Inferior vena cava |
| **Common Neoplastic Causes** | Bronchogenic carcinoma, Mediastinal lymphoma | Hepatocellular carcinoma, Renal cell carcinoma |
| **Key Clinical Signs** | Dilated head/neck/arm veins, dusky cyanosis, respiratory distress | Leg oedema, dilated lower abdominal veins, massive proteinuria |
| **Mechanism of Spread** | External compression or direct invasion | Intravascular growth/extension (can reach right atrium) |

> **Mnemonic for Vena Caval Syndromes:**
> *   **S**uperior **V**ena **C**ava: "**S**uper **V**isible **C**yanosis" (caused by **B**ronchogenic/**M**ediastinal tumours — think **B**reathing & **M**iddle chest).
> *   **I**nferior **V**ena **C**ava: "**I**nflated **V**eins & **C**asts/proteinuria" (caused by **H**epato-**R**enal cancers — think **H**alf **R**oute up from the abdomen).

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
