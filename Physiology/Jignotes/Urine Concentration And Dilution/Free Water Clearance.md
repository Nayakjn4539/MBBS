---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 357
---

# Free Water Clearance

### Definition and Concept
Free Water Clearance ($C_{H_2O}$) is the volume of [[Blood|blood plasma]] that is cleared of solute-free water per unit time by the kidneys. It is a quantitative measure used to evaluate the [[kidney]]'s ability to concentrate and dilute urine independently of solute excretion. 
*   It serves as a highly effective diagnostic tool for assessing tubular function.
*   The parameter helps determine whether the kidneys are actively conserving water (antidiuresis) or excreting excess water (water diuresis).

### Osmolar Clearance ($C_{osm}$)
To calculate Free Water Clearance, one must first determine the [[Osmolar Clearance]] ($C_{osm}$). 
*   **Definition:** The volume of plasma cleared of all osmotically active solutes each minute to excrete urine with the same specific gravity/osmolality as plasma.
*   **Formula:** 
    $C_{osm} = \frac{U_{osm} \times V}{P_{osm}}$
    *   **$U_{osm}$** = Urine osmolality
    *   **$P_{osm}$** = Plasma osmolality
    *   **$V$** = Urine flow rate (mL/min)

### Calculation of Free Water Clearance
Free Water Clearance is derived by subtracting the Osmolar Clearance from the actual Urine flow rate.
*   **Formula:** 
    $C_{H_2O} = V - C_{osm}$

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step calculation of free water clearance from urine and plasma osmolality values

### Clinical Interpretation of $C_{H_2O}$
The value of Free Water Clearance can be positive, negative, or zero, depending on the body's hydration status and the action of Anti-Diuretic Hormone (ADH).

| **Free Water Clearance Value** | **Urine Tonicity** | **Physiological State** | **Common Clinical Conditions** |
| :--- | :--- | :--- | :--- |
| **Positive ($C_{H_2O} > 0$)** | Hypotonic ($U_{osm} < P_{osm}$) | **Water diuresis:** Excretion of water in excess of solutes. | [[Diabetes Insipidus]], Psychogenic polydipsia (excess water drinking). |
| **Negative ($C_{H_2O} < 0$)** | Hypertonic ($U_{osm} > P_{osm}$) | **Antidiuresis:** Solutes are excreted in excess of water; water is conserved. Also known as **Free Water Reabsorption** ($T^c_{H_2O}$). | Syndrome of inappropriate ADH secretion (SIADH), Dehydration. |
| **Zero ($C_{H_2O} = 0$)** | Isosmotic ($U_{osm} = P_{osm}$) | Inability to alter urine tonicity. | [[Acute renal failure\|Renal failure]] (loss of concentrating/diluting ability), use of certain [[Classification and mechanism of action of diuretics\|diuretics]]. |

### Clinical Applications
Measuring Free Water Clearance is particularly useful in differentiating the underlying causes of polyuria.
*   **Diabetes Insipidus:** Presents with a high positive $C_{H_2O}$ because the lack of ADH (or renal unresponsiveness to it) prevents water reabsorption in the collecting ducts, leading to massive excretion of dilute urine.
*   **[[Diabetes Mellitus]]:** Causes an [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]] due to glycosuria. The $C_{H_2O}$ may be close to zero because large amounts of solutes and water are excreted proportionally, making the urine nearly isosmotic to plasma.
*   **Primary Polydipsia:** Characterized by a high positive $C_{H_2O}$ due to the physiological suppression of ADH in response to excess water intake.

> **Mnemonic for Free Water Clearance Interpretation:**
> *   **P**ositive = **P**ees out water (Dilute urine / Lack of ADH).
> *   **N**egative = **N**eeds water (Concentrated urine / Excess ADH).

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
