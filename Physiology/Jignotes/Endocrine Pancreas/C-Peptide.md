---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 922
---

# C-Peptide

### C-Peptide (Connecting Peptide)

> [!warning] Diagram Alert
> flowchart showing the synthesis of insulin from preproinsulin to proinsulin and its enzymatic cleavage into mature insulin and c-peptide within the secretory vesicle

**Overview and Origin**
*   **C-Peptide** is a short polypeptide produced and secreted by the **[[beta cells]]** of the **[[Islets of Langerhans]]** within the **endocrine pancreas**.
*   It is created as a byproduct during the structural formation and chemical modification of mature **[[insulin]]**. 

**Synthesis and Secretion Pathway**
*   **Translation:** Synthesis begins in the [[endoplasmic reticulum]] with the formation of **preproinsulin**.
*   **Processing to Proinsulin:** preproinsulin is quickly cleaved to form the single-chain precursor **[[proinsulin]]**.
*   **Enzymatic Cleavage:** Within the secretory vesicles (or granules) processed by the [[Golgi apparatus]], proinsulin is cleaved by specific enzymes known as **[[Prohormones#Prohormone Convertases|prohormone convertases]]** (specifically **PC1** and **PC2**). 
*   **Formation of Products:** This cleavage removes the central connecting portion of the peptide, leaving behind a mature insulin molecule (consisting of an A chain and a B chain linked by disulfide bonds) and the freed **C-peptide**.
*   **Equimolar Secretion:** Because every single molecule of proinsulin yields exactly one molecule of insulin and one molecule of C-peptide, they are packaged together in the secretory granules and released into the bloodstream in strict **equimolar concentrations** (a 1:1 ratio).

**Clinical and Diagnostic Significance**
Measuring C-peptide levels in the blood provides critical diagnostic information in endocrinology:
*   **Marker of Beta Cell Function:** Because it is co-secreted with insulin in equimolar amounts, C-peptide serves as a highly reliable marker of endogenous beta cell activity.
*   **Evaluating [[Management of Diabetes Mellitus|Insulin Therapy]] Patients:** Exogenous, commercially manufactured insulin administered to patients with **[[diabetes mellitus]]** does not contain C-peptide. Therefore, checking a patient's C-peptide level allows a physician to accurately measure the patient's *residual* or endogenous beta cell function without the reading being skewed by the injected insulin.
*   **Assessing Insulin Sensitivity:** Estimating C-peptide levels is routinely used in clinical evaluations to assess true pancreatic output and broader insulin sensitivity profiles.

**Mnemonic**
To remember the clinical utility of C-Peptide, use the mnemonic **C-PEPTIDE**:
**C**onnecting **P**eptide **E**quals **P**ancreatic **T**rue **I**nsulin **D**etermination **E**xactly. 
*(This reminds you that C-peptide determines the exact amount of true, endogenous pancreatic insulin produced, distinct from exogenous injections).*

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
