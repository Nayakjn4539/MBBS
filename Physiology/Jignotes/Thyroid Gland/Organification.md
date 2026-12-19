---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 874
---

# Organification

### Organification of Thyroglobulin

**Definition**
Organification is the crucial biochemical step in thyroid hormone synthesis where reactive [[iodine]] ($I^0$ or $I_2$) is covalently bound to the tyrosine residues of the [[thyroglobulin]] molecule. 

**Location**
This process occurs at the apical border of the thyroid follicular cells, specifically within the colloid lumen. It takes place immediately as thyroglobulin is secreted into the lumen via exocytosis.

**Prerequisite: Oxidation**
Before organification can occur, negatively charged iodide ($I^-$), which was trapped from the blood, must be oxidized into its reactive, uncharged form, iodine ($I_2$). This oxidation is catalyzed by the enzyme [[thyroid peroxidase]] (TPO) using [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$) as the electron acceptor. 

> [!warning] Diagram Alert
> biochemical flowchart showing the oxidation of iodide to iodine by thyroid peroxidase, followed by the step-by-step iodination of tyrosine residues on thyroglobulin to form MIT and DIT

### Mechanism and Steps of Organification

The entire sequence of iodination reactions is catalyzed by the membrane-bound enzyme complex thyroid peroxidase (TPO), which spans the apical membrane. The process occurs in two sequential steps:

1. **Formation of MIT:** Reactive iodine attacks the thyroglobulin molecule and is incorporated into the carbon-3 position of an exposed [[tyrosine]] ring. This single iodination forms **monoiodotyrosine (MIT)**.
2. **Formation of DIT:** A subsequent iodination reaction occurs at the carbon-5 position of the same MIT residue, producing **diiodotyrosine (DIT)**.

*(Note: Following organification, these MIT and DIT molecules undergo a coupling reaction, also mediated by TPO, to form the active [[thyroid hormones]], [[triiodothyronine]] ($T_3$) and [[thyroxine]] ($T_4$).)*

### Clinical Significance and Pathophysiology

| Clinical Condition/Intervention | Mechanism Involving Organification |
| :--- | :--- |
| **Pharmacological Inhibition** | Thionamides (such as propylthiouracil, methimazole, and carbimazole) are antithyroid drugs used to treat [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]. They function by competitively inhibiting thyroid peroxidase, effectively blocking the organification of tyrosine and subsequent coupling reactions. |
| **Wolff-Chaikoff Effect** | Administration of high doses of exogenous iodide transiently inhibits the organification process. This autoregulatory phenomenon prevents the overproduction of thyroid hormones in the presence of excess iodine. |
| **Organification Defect** | A congenital disorder where the thyroid gland effectively traps iodide but fails to rapidly incorporate it into tyrosine (often due to a genetic TPO defect). |

**Diagnostic Testing for Organification Defects:**
If an organification defect is suspected, it can be tested using the **Perchlorate Discharge Test**. 
* Normally, a radioactive iodine tracer is given and is rapidly organified. 
* If an individual has an organification defect, administering competitive anions like perchlorate or thiocyanate will block further iodide trapping and cause the unorganified, unbound radioactive iodide to rapidly wash out (discharge) from the gland down its concentration gradient.

> **Mnemonic for Thyroid Hormone Synthesis Steps:**
> **TOC** is a standard for quality, just like the **TOC**s of thyroid synthesis:
> *   **T**rapping (Iodide is pumped into the cell)
> *   **O**rganification (Iodine binds to Tyrosine)
> *   **C**oupling (MIT and DIT combine to make $T_3$ and $T_4$)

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
