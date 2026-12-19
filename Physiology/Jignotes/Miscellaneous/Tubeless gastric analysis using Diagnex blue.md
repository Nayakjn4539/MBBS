---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1524
---

### Tubeless Gastric Analysis Using Diagnex Blue

**Overview**
Tubeless gastric analysis is an alternative diagnostic procedure used to assess the acid secretion status of the stomach without the physical discomfort of passing a Ryle's tube (nasogastric intubation). 

**Mechanism of Action**
The procedure relies on an orally administered compound called Diagnex blue, which contains a specific cation exchange resin. 

> [!warning] Diagram Alert
> flowchart showing the sequence of Diagnex blue ingestion, dye displacement by gastric acid in the stomach, absorption into blood, and colorimetric estimation in urine

1. **Administration:** The patient orally ingests the Diagnex blue preparation.
2. **Displacement:** In the stomach, if gastric acid (HCl) is present, the acid displaces the azure dye that is bound to the resin.
3. **Absorption:** The newly liberated azure dye is then absorbed from the gastrointestinal tract directly into the [[blood]].
4. **Excretion:** The dye travels through the systemic circulation and is subsequently excreted by the kidneys into the urine.
5. **Estimation:** The concentration of the blue dye present in the collected urine is measured colorimetrically.

**Interpretation**
* The amount of dye excreted in the urine serves as an indirect indicator of the amount of gastric acid produced by the stomach.
* A lack of dye in the urine suggests an absence of adequate gastric acid to displace the resin, pointing toward conditions like achlorhydria.

**Clinical Merits and Demerits**

| Feature | Description |
| :--- | :--- |
| **Advantage** | Avoids the severe discomfort and gag reflex associated with the insertion of a Ryle's tube. |
| **Disadvantage** | The test may not always be entirely accurate compared to direct aspiration and fractional analysis of gastric juice. |

**Mnemonic**
To easily remember the steps of the Diagnex blue test, remember the acronym **BLUE**:
* **B** - **B**y mouth (administered orally)
* **L** - **L**iberated by gastric acid
* **U** - **U**rine excretion
* **E** - **E**stimated colorimetrically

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
