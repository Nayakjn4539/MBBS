---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1516
---

# Heidenhains pouch experiment

### Heidenhain Pouch Experiment

> [!warning] Diagram Alert
> experimental surgical design of a denervated heidenhain pouch separated from the main stomach body

#### Overview and Historical Context
The Heidenhain pouch is a classic experimental surgical model used extensively in the past to study the gastric phase of gastric secretion. 
* **Inventor:** It was developed by the German physiologist Rudolf Peter Heinrich Heidenhain (1834–1897), a pioneer in evaluating salivary secretions and gastric secretions, who also promoted the intracellular theory of secretory phenomena.
* **Current Status:** While foundational for modern gastroenterology, pouch experiments (which also include the Bickel pouch, Farrell pouch, and Ivy pouch) are rarely performed today and hold primarily academic and historical importance. 

#### Experimental Design and Physiology
The core goal of the experiment was to collect and analyze pure gastric juice without contamination from food, allowing researchers to isolate and identify the triggers for gastric acid secretion.
* **Anatomical Construction:** A small pouch is surgically sectioned off from the main body of the stomach of an experimental animal. It is separated from the main stomach cavity by a double layer of mucous membrane.
* **Denervation:** The defining characteristic of the Heidenhain pouch is that it is a **denervated pouch**. The vagal [[Pharynx#Nerve Supply|nerve supply]] to this isolated segment is intentionally severed during the surgical creation.
* **Physiological Application:** Because the nerve supply is cut but the [[Waldeyer's ring#Blood Supply|blood supply]] remains intact, this pouch helps to study the influence of neural factors on gastric secretion. By eliminating the direct neural input, researchers could observe gastric responses driven strictly by circulating chemical factors and hormonal factors (like [[gastrin]]) that arrive via the bloodstream. 

#### Comparison of Classic Gastric Pouches

| Feature | Heidenhain Pouch | Pavlov Pouch |
| :--- | :--- | :--- |
| **Nerve Supply** | Severed (denervated pouch) | Intact |
| **Blood Supply** | Intact | Intact |
| **Primary Scientific Purpose** | Studies the influence of neural factors (by observing their absence) and isolates chemical factors. | Studies both neural factors and chemical factors controlling gastric acid secretion. |

#### Easy to Remember Mnemonic
*   **H**eidenhain **H**alts the nerves (The Heidenhain pouch is denervated).
*   **P**avlov **P**rotects the nerves (The Pavlov pouch is innervated).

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
