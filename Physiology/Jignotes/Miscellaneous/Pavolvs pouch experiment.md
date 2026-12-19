---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1515
---

# Pavolvs pouch experiment

### Pavlov Pouch Experiment

**Overview**
The Pavlov pouch is a classical experimental surgical model used extensively to study the gastric phase of gastric secretion. It allows for the precise measurement of gastric acid and gastric juice in response to various stimuli without the secretions mixing with ingested food.

**Anatomical Design & Surgical Procedure**
*   **Separation:** A small pouch is surgically created and physically separated from the main body of the stomach using a double layer of mucous membrane.
*   **Intact Connections:** Unlike some other experimental models, the Pavlov pouch is constructed in a way that meticulously preserves both its intact [[Pharynx#Nerve Supply|nerve supply]] and [[Waldeyer's ring#Blood Supply|blood supply]].
*   **Collection:** Because it is an isolated compartment, researchers can collect pure, unmixed gastric secretion directly from the pouch while the main stomach processes food normally.

> [!warning] Diagram Alert
> anatomy of a pavlov pouch showing the separated stomach compartment with intact vagal nerve supply and blood vessels

**Physiological Significance & Application**
Because the [[Facial Nerve#Vascular Supply|vascular supply]] and neural innervation remain entirely intact, the Pavlov pouch accurately reflects the normal physiological responses of the whole stomach.
*   **Neural Factors:** It can be used to study direct nervous system stimulation (e.g., via the vagus nerve) and its effect on gastric acid secretion.
*   **Chemical Factors:** It is simultaneously used to study the effect of circulating Functional Organization Of The Human Body And Control Of Internal Environment and chemicals transported via the preserved blood supply.

**Comparison with Other Experimental Pouches**
To fully isolate and understand the mechanisms of gastric secretion, the Pavlov pouch is one of five different types of pouches (along with the Heidenhain pouch, Bickel pouch, Farrell pouch, and Ivy pouch) used to study the gastric phase. 

| Pouch Type | Nerve Supply | Blood Supply | Primary Use |
| :--- | :--- | :--- | :--- |
| **Pavlov Pouch** | Intact | Intact | Used to study the combined influence of both neural factors and chemical factors on gastric acid secretion. |
| **Heidenhain Pouch** | Severed (Denervated) | Intact | A denervated pouch used specifically to study the influence of neural factors on gastric secretion (by observing how the stomach behaves in their complete absence). |

**Mnemonic**
To easily remember the difference between the two most heavily tested gastric pouches:
*   **P**avlov = **P**arasympathetic innervation is **P**reserved.
*   **H**eidenhain = **H**acked nerves (denervated).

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
