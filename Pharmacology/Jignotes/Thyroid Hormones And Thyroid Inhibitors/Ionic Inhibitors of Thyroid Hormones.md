---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 245
---

# Ionic Inhibitors of Thyroid Hormones

**Mechanism of Action**
* Ionic inhibitors are monovalent anions that competitively inhibit the [[sodium-iodide symporter]] (NIS) located at the basolateral membrane of thyroid follicular cells.
* By blocking this transporter, they prevent the active transport and concentration of iodide into the cell, a process known as [[iodide trapping]].
* Inhibition of this initial step of thyroid hormone synthesis deprives the [[thyroid gland]] of the essential [[iodine]] required to form [[triiodothyronine]] (T3) and [[thyroxine]] (T4).

> [!warning] Diagram Alert
> mechanism of action of ionic inhibitors blocking the sodium-iodide symporter at the basolateral membrane of thyroid follicular cells

**Examples of Ionic Inhibitors**
The major chemical agents in this class include:
* **Thiocyanate** 
* **Perchlorate**
* **Fluoborate**
* **Pertechnetate**
* **Nitrates**

*Mnemonic to remember the examples:*
**"P**lease **P**rotect **T**he **F**ollicles **N**ow"
* **P**erchlorate
* **P**ertechnetate
* **T**hiocyanate
* **F**luoborate
* **N**itrates

**Clinical Significance and Toxicity**
* **Obsolescence in Therapy:** While these agents effectively reduce thyroid hormone production, they are highly toxic and are now considered obsolete in modern clinical practice for the direct therapeutic management of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]. 
* **Environmental and Dietary Sources of Thiocyanate:** Clinically relevant exposure to thiocyanate can occur through non-pharmacological routes, which may incidentally impact thyroid function:
  * **Diet:** Consumption of certain goitrogenic foods, such as cabbage.
  * **Lifestyle:** Cigarette smoking generates endogenous thiocyanate.
  * **Drug Metabolism:** The potent vasodilator sodium nitroprusside is metabolized into thiocyanate in the body, which can inhibit iodide trapping with prolonged or high-dose use.

**Summary Table of Ionic Inhibitors**

| Agent | Target | Clinical Status | Notable Sources / Notes |
| :--- | :--- | :--- | :--- |
| **Thiocyanate** | sodium-iodide symporter | Obsolete for direct therapy | Sourced from cabbage, cigarette smoking, and the metabolism of sodium nitroprusside. |
| **Perchlorate** | sodium-iodide symporter | Obsolete | Known for severe toxicity profile. |
| **Fluoborate** | sodium-iodide symporter | Obsolete | Toxic anion. |
| **Pertechnetate** | sodium-iodide symporter | Obsolete | Toxic anion. |
| **Nitrates** | sodium-iodide symporter | Obsolete | Toxic anion. |

*(Note: While not strictly classified as a classical "ionic inhibitor" of trapping, excess iodide itself can also interfere with multiple steps of thyroid hormone synthesis—including the sodium-iodide symporter, hormone release, and the coupling reaction—acting as a temporary inhibitor of thyroid function).*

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
