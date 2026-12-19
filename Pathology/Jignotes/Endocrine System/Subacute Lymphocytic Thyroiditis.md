---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 864
---

# Subacute Lymphocytic Thyroiditis
*(Also known as Painless Thyroiditis or Postpartum Thyroiditis)*

### Epidemiology and Clinical Setting
* **Demographics**: It predominantly affects **middle-aged women**. 
* **Clinical Setting**: It most frequently occurs in the **postpartum period**, which is why it is commonly referred to in clinical practice as Postpartum Thyroiditis.
* **Presentation**: As the alternative name implies, the [[thyroid gland]] enlargement is strictly **painless**, which serves as a major clinical differentiator from other forms of subacute inflammation.

### Aetiopathogenesis and Genetics
* **Nature of Disease**: Pathologically and immunologically, it is considered to be a variant of **[[Hashimoto thyroiditis]]**.
* **Genetic Associations**: There is a well-documented genetic predisposition. The disease is strongly associated with specific Human Leukocyte Antigen (HLA) genotypes:
  * **HLA-DR3**
  * **HLA-DR5**

### Laboratory Findings and Serology
Because of its autoimmune overlap with Hashimoto thyroiditis, serological testing reveals a similar autoantibody profile. 
* Patients typically demonstrate increased serum levels of:
  * **Anti-thyroglobulin antibodies**.
  * **Anti-thyroid peroxidase antibodies** (Anti-TPO).
* Depending on the stage of the disease, [[thyroid function tests]] may show transient [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]] (due to immune-mediated follicular destruction and release of pre-formed thyroid hormones) followed by a phase of [[Pathology/Jignotes/Endocrine System/Hypothyroidism]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the tri-phasic clinical progression of Subacute Lymphocytic Thyroiditis: Transient Hyperthyroidism → Hypothyroidism → Euthyroid Recovery

### Mnemonic
To quickly recall the salient features of Subacute Lymphocytic Thyroiditis for exams, remember the **"4 P's"**:
* **P**ainless 
* **P**ostpartum women
* **P**eroxidase antibodies elevated (Anti-TPO)
* **P**art of Hashimoto thyroiditis spectrum

### Differential Diagnosis Table
To avoid confusion in exams, it is crucial to differentiate it from the other major subacute thyroid condition.

| Feature | Subacute Lymphocytic Thyroiditis | Subacute Granulomatous Thyroiditis |
| :--- | :--- | :--- |
| **Alternative Names** | Painless thyroiditis, Postpartum thyroiditis | de Quervain thyroiditis, Viral thyroiditis |
| **Clinical Hallmark** | **Painless** neck mass | **Painful** and tender neck mass |
| **Pathogenesis** | Autoimmune (variant of Hashimoto thyroiditis) | Post-viral infection |
| **Autoantibodies** | Markedly increased (Anti-TPO, Anti-Tg) | Usually negative or very low |
| **HLA Association** | HLA-DR3 and HLA-DR5 | HLA-B35 |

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
