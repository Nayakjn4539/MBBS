---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 675
---

# Desmopressin

### Desmopressin (DDAVP) in Coagulation

**Overview**
*   Desmopressin (also chemically known as 1-deamino-8-D-arginine vasopressin) is a synthetic arginine analogue of the endogenous peptide hormone [[Antidiuretic Hormone|vasopressin]] (or antidiuretic hormone). 
*   Although primarily recognized for its antidiuretic properties, it possesses significant clinical utility in the management of bleeding disorders by enhancing specific components of the coagulation cascade.

**Mechanism of Action in Hemostasis**
*   **Receptor Specificity:** The procoagulant actions of desmopressin are mediated specifically through the activation of extrarenal V2 receptors.
*   **Release of Coagulation Factors:** Activation of these receptors leads to the secretion and subsequent elevation of circulating levels of key hemostatic proteins stored in the vascular endothelium:
    *   Procoagulant factor VIII.
    *   [[Platelets|von Willebrand factor]].
*   *Note on Cellular Mechanism:* The exact physiological pathway is complex. Experimental evidence shows that the release of von Willebrand factor does not occur if desmopressin is applied directly to isolated [[blood vessels]] or cultured [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. This indicates that the process is not entirely direct and likely relies on the involvement of undefined intermediate factors within the body.

> [!warning] Diagram Alert
> Flowchart showing Desmopressin administration leading to extrarenal V2 receptor activation and subsequent release of Factor VIII and von Willebrand factor from the vascular endothelium

**Clinical Indications**
*   **[[Hemophilia]]:** Desmopressin is a crucial adjunct in hemophilia therapy. It is specifically identified as a drug utilized in the treatment of mild hemophilia to prevent or control bleeding episodes. 
*   **Non-Coagulation Uses:** Beyond hemostasis, it is the drug of choice for neurogenic diabetes insipidus (of pituitary origin) and is also indicated for primary nocturnal enuresis (bedwetting) in children and adults.

**Mnemonic for Desmopressin (DDAVP) in Coagulation**
Remember the acronym **DDAVP**:
*   **D**esmopressin
*   **D**elivers
*   **A**dditional
*   **V**on Willebrand factor &
*   **P**rocoagulant Factor VIII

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
