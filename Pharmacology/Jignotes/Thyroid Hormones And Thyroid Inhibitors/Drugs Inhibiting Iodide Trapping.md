---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 242
---

# Drugs Inhibiting Iodide Trapping

### Drugs Inhibiting Iodide Trapping (Anion Inhibitors)

**Overview**
Drugs that inhibit [[iodide trapping]] interfere with the initial step of thyroid hormone synthesis. They are collectively referred to as anion inhibitors because they are monovalent anions that compete with the uptake of endogenous iodide. 

**Mechanism of Action**
*   Normally, [[iodine]] is actively transported from the bloodstream into the thyroid follicular cells by a specialized transport membrane protein known as the Na+-I- symporter (also referred to as NIS).
*   Anion inhibitors act as competitive antagonists at the Na+-I- symporter.
*   By blocking this transporter, they prevent the intracellular accumulation of iodine, thereby halting the synthesis of [[thyroid hormones]].

> [!warning] Diagram Alert
> Mechanism of action of anion inhibitors competitively blocking the Na+-I- symporter at the basolateral membrane of thyroid follicular cells

**Examples of Iodide Trapping Inhibitors**
The major chemical compounds that fall into this category include:
*   Thiocyanates
*   Perchlorates
*   Fluoborates
*   Pertechnetates
*   Nitrates

*Mnemonic to remember the inhibitors: **P**lease **T**ry **F**inding **N**ew **P**athways*
*   **P**erchlorates
*   **T**hiocyanates
*   **F**luoborates
*   **N**itrates
*   **P**ertechnetates

**Clinical Status and Toxicity**
*   **Therapeutic utility:** These agents are considered to be highly toxic to patients.
*   **Current status:** Due to their severe toxicity profile, their clinical application as [[antithyroid drugs]] in the pharmacological management of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] is now completely **obsolete**. 

**Clinical Correlates and Sources of Exposure**
Although no longer prescribed therapeutically, thiocyanate remains clinically relevant as it can be produced endogenously within the body through various dietary, environmental, and pharmacological exposures. Common sources leading to thiocyanate production include:
*   Consumption of certain cruciferous vegetables, such as cabbage.
*   Cigarette smoking.
*   Metabolism of the intravenously administered vasodilator, sodium nitroprusside.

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
