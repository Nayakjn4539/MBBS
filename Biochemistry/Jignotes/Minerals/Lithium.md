---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 691
---

# Lithium

### Basic Properties and Body Distribution

Lithium (Li) is an alkali metal with the atomic number 3, making it the lightest element in its chemical group. While its exact physiological requirement in humans is not fully defined, it functions as an essential growth factor in tissue culture. 

*   **Average Intake:** The mean dietary intake of Lithium is approximately 50 mg/day.
*   **Tissue Distribution:** Normal human skeletal muscles contain roughly 2–200 ng/g of weight, with significantly higher concentrations localized within the brain.

### Therapeutic Uses and Dosage

Lithium is a cornerstone pharmacological agent used extensively in the treatment of psychiatric disorders. 

*   **Primary Indication:** It is heavily utilized in managing manic depressive psychosis (commonly known as [[bipolar disorder]]) because it effectively counteracts both manic and depressive episodes.
*   **Dosage:** The typical therapeutic dose ranges between 25–500 mg/day.
*   **Therapeutic Window:** Lithium has a notoriously narrow margin of safety. The therapeutically optimum concentration of Lithium in plasma is 7–10 mg/mL, whereas concentrations reaching 12 micrograms are considered toxic. Because of this narrow therapeutic index, patients on Lithium therapy require constant monitoring of their blood levels.

### Mechanism of Action

The exact mechanism by which Lithium stabilizes mood involves the direct modulation of intracellular signaling pathways and neurotransmitters in the [[central nervous system]]:

1.  **Enzyme Inhibition:** Lithium directly inhibits the enzyme inositol phosphatase.
2.  **Intracellular Signaling:** This inhibition leads to an increased concentration and accumulation of inositol phosphate within the brain.
3.  **Neurotransmitter Modulation:** It elevates the levels of the neurotransmitter [[serotonin]] while simultaneously reducing the levels of [[catecholamines]] in brain tissue.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of lithium in the brain including inositol phosphatase inhibition and neurotransmitter modulation

### Toxicity and Clinical Complications

Due to its narrow margin of safety, Lithium toxicity is a significant clinical concern and can manifest across multiple organ systems. 

| Organ System | Clinical Complication | Mechanism / Note |
| :--- | :--- | :--- |
| **Thyroid Gland** | [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]] | Chronically inhibits thyroid hormone release and synthesis. |
| **Parathyroid Gland** | [[Hyperparathyroidism]] | Leads to altered calcium homeostasis. |
| **Electrolyte Balance** | [[Hypercalcemia]] | Frequently caused by the associated overactivity of the parathyroid gland. |
| **Renal System** | Kidney damage | General nephrotoxicity with prolonged use. |
| **Renal Tubules** | Type II Renal Tubular Acidosis | Induces a distal [[Metabolic Acidosis\|Renal Tubular Acidosis]] defect (also noted as Type II RTA in some classifications) resulting in impaired acid-base balance. |

### Mnemonic for Lithium Pharmacology and Toxicity

To easily remember the key features and side effects of Lithium, use the mnemonic **LITHIUM**:
*   **L** – **L**evels require constant blood monitoring (narrow therapeutic window)
*   **I** – **I**nositol phosphatase inhibitor
*   **T** – **T**hyroid dysfunction (hypothyroidism)
*   **H** – **H**ypercalcemia and **H**yperparathyroidism
*   **I** – **I**ncreases serotonin
*   **U** – **U**rine/Kidney issues (Type II Renal Tubular Acidosis)
*   **M** – **M**anic depressive psychosis treatment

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
