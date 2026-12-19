---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 267
---

# Nonketotic Hyperglycaemic Coma

**Nonketotic hyperglycaemic coma** (also known as **hyperglycaemic hyperosmolar syndrome** or HHS) is a severe, life-threatening metabolic emergency typically seen in elderly patients with **[[type 2 diabetes mellitus]]**. It is marked by profound fluid depletion and hyperosmolality without significant accumulation of ketone bodies.

#### Clinical and Diagnostic Features
The clinical picture of a patient presenting with this condition is defined by extreme metabolic derangements and neurological compromise:
*   **Blood glucose levels:** Markedly elevated, universally **> 600 mg/dL**.
*   **Serum osmolality:** Calculated at **> 320 mOsm/L**.
*   **Neurological signs:** Rapidly deteriorating **mental status**, confusion, potential **[[seizures]]**, and ultimately progression to **[[coma]]**.
*   **Hydration status:** Severe **dehydration** and volume depletion.

#### Etiopathogenesis
While the exact initial cause can sometimes be obscure, the condition is usually precipitated by factors that result in severe **dehydration** (similar to those triggering diabetic ketoacidosis). 

> [!warning] Diagram Alert
> Flowchart illustrating the cascading pathogenesis of Nonketotic Hyperglycaemic Coma from initial glycosuria to eventual coma

1. Uncontrolled **[[glycosuria]]** secondary to poorly managed **[[diabetes mellitus]]** leads to massive osmotic **diuresis**.
2. This sustained diuresis produces severe **dehydration** and **haemoconcentration** over a period of several days.
3. As total body water is depleted, **urine output** eventually decreases.
4. With reduced renal clearance, **[[glucose]]** accumulates rapidly in the bloodstream, drastically elevating **blood osmolality**.
5. The hyperosmolar state shifts water out of central nervous system cells, resulting in altered **mental status**, **coma**, and, if not vigorously treated, death.

#### Pharmacotherapy and Management
Vigorous and prompt treatment is critical to patient survival. The approach focuses on reversing the fluid deficit, correcting electrolytes, and normalizing glucose levels safely. 

| Therapeutic Aspect | Management Strategy | Rationale / Notes |
| :--- | :--- | :--- |
| **Fluid Resuscitation** | Vigorous intravenous fluids | Reverses severe **dehydration** and **haemoconcentration** caused by prolonged osmotic **diuresis**. |
| **Insulin Administration** | **Intravenous insulin** infusion | Corrects extreme **hyperglycaemia**. Notably, patients with a **nonketotic hyperglycaemic hyperosmolar state** may be *more sensitive* to **[[insulin]]** than those presenting with **[[diabetic ketoacidosis]]**. |
| **Electrolyte Correction** | **[[Potassium]]** ($K^+$) replacement | An integral part of therapy to address the major **potassium** deficit associated with the massive osmotic diuresis. |
| **Transition Therapy** | Subcutaneous **long-acting insulin** | Must be administered prior to discontinuing the **intravenous insulin** infusion to maintain basal glycaemic control. |

*Note: While **subcutaneous insulin** regimens can be effective, intravenous administration is often the most appropriate route in severe hyperosmolar states to ensure rapid and predictable absorption.*

#### Mnemonic to Remember the Core Features
**HHS COMA**
*   **H**igh **blood glucose** (>600 mg/dL)
*   **H**igh **serum osmolality** (>320 mOsm/L)
*   **S**eizures and declining **mental status**
*   **C**oncentrated blood (**haemoconcentration**)
*   **O**lder patients (**type 2 diabetes mellitus**)
*   **M**ajor **potassium** deficit
*   **A**bsence of significant ketosis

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
