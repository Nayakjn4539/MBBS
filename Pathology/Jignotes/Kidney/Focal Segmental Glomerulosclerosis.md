---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 687
---
# Focal Segmental Glomerulosclerosis
Focal Segmental Glomerulosclerosis is a major cause of [[General Medicine/Jignotes/Renal/Nephrotic Syndrome|Nephrotic Syndrome]] in adults, representing the most common cause of nephrotic syndrome among Hispanic and African American populations. 
As the name implies, the sclerosis (scarring/collagen deposition) in this condition affects the kidney in a specific pattern:
*   **Focal:** Involves *some* but not all glomeruli (typically less than 50% of the glomeruli are affected).
*   **Segmental:** Involves only a *part* or segment of the affected glomerular tuft.

#### Aetiology and Classification
FSGS can be broadly classified into primary and secondary forms based on the underlying cause. 

**1. Primary FSGS**
*   Usually **idiopathic** (unknown pathogenesis).

**2. Secondary FSGS**
Secondary forms arise as a maladaptive response to previous renal injury or in association with various systemic conditions:
*   [[HIV  AIDS|HIV infection]]
*   Heroin abuse
*   Sickle cell anaemia
*   [[Systemic hypertension]]
*   Renal ablation surgery (loss of renal mass leading to hyperfiltration)
*   [[Reflux nephropathy]]

> **Mnemonic for Secondary Causes of FSGS:**
> **H**eroes **H**ate **S**inging **H**ard **R**ock **R**hythms
> *   **H**IV
> *   **H**eroin
> *   **S**ickle cell anaemia
> *   **H**ypertension
> *   **R**enal ablation
> *   **R**eflux nephropathy

#### Pathology and Microscopic Findings

> [!warning] Diagram Alert
> A comparative illustration showing a normal glomerulus next to a glomerulus demonstrating focal segmental sclerosis, highlighting the localized area of collagen deposition and hyalinosis within the capillary tuft.

| Investigation                | Characteristic Findings                                                                                                                                                                                                 |
| :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Light Microscopy (LM)**    | Shows **focal and segmental sclerosis** on H&E stain. The affected segments show capillary obliteration, increased matrix (collagen deposition), and hyalinosis. The unaffected glomeruli may appear completely normal. |
| **Electron Microscopy (EM)** | Demonstrates heterogenous **effacement of foot processes** of the podocytes. No true immune complex deposits are seen.                                                                                                  |
| **Immunofluorescence (IFM)** | Typically negative for specific primary immune complexes. However, non-specific trapping of **[[IgM]]** and **C3** may be visualized within the sclerotic segments.                                                     |

#### Clinical Features and Prognosis
*   **Presentation:** Patients classically present with nephrotic syndrome characterized by massive proteinuria (>3.5 g/day), hypoalbuminaemia, hyperlipidaemia, and lipiduria. 
*   **Proteinuria Type:** Unlike [[minimal change disease]], the [[proteinuria]] in FSGS is typically non-selective.
*   **Treatment Response:** Patients generally show a **poor response to steroids**.
*   **Disease Progression:** The condition has a highly progressive course and frequently advances to [[chronic renal failure]].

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
