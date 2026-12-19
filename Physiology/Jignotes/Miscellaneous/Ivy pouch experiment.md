---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1519
---

# Ivy pouch experiment

*Please note: The detailed procedural mechanisms of the Ivy pouch experiment rely on external medical and physiological knowledge as they are not explicitly described in the provided texts. You may want to independently verify this specific information. The texts do, however, index the Ivy pouch and describe related experimental gastric pouches.*

### Introduction to Gastric Pouches
In experimental gastrointestinal physiology, various surgically created gastric pouches are used in animal models (usually dogs) to study the distinct phases and regulatory mechanisms of gastric secretion. By altering the neural and vascular connections of these pouches, physiologists can isolate the specific effects of the vagus nerve (neural control) versus blood-borne hormones (humoral control) on [[parietal cells]] and [[chief cells]]. 

### The Ivy Pouch Experiment (Ivy-Farrell Pouch)

The Ivy pouch, often referred to historically in conjunction with the Farrell pouch, represents a monumental experimental model used to definitively prove the existence of the gastric hormone known as [[gastrin]].

#### Objective of the Experiment
The primary goal was to demonstrate that gastric acid secretion could be stimulated purely by a humoral factor (a substance traveling through the bloodstream) without any direct neural input from the [[central nervous system]] or [[enteric nervous system]].

#### Experimental Procedure
1. **Creation of the Pouch:** A small section of the stomach was surgically isolated from the main body of the stomach.
2. **Autotransplantation:** This isolated gastric pouch was completely excised and transplanted to a distant site in the body, such as the subcutaneous tissue or the mammary gland.
3. **Revascularization:** New [[blood vessels]] were allowed to grow into the transplanted pouch to establish a functional [[Waldeyer's ring#Blood Supply|blood supply]] (systemic circulation). 
4. **Denervation:** Because the pouch was physically moved to a different anatomical location, it was completely and permanently denervated. All connections to the vagus nerve and local enteric nerve plexuses were definitively severed.

#### Observations and Results
*   When the animal was fed and food entered the intact main stomach, the main stomach secreted gastric juice.
*   Simultaneously, the distantly transplanted Ivy pouch also began to secrete gastric acid and pepsinogen. 

#### Physiological Significance
Because the transplanted gastric tissue lacked any neural connections to the brain or the main [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], the secretory response could not be mediated by a neural reflex. The experiment conclusively proved that the presence of food in the stomach triggers the release of a blood-borne humoral factor (later identified as gastrin secreted by G cells) that travels through the systemic circulation to stimulate gastric secretion at distant sites.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of the Ivy Pouch experiment, showing food entering the main stomach, the subsequent release of gastrin into the bloodstream, and the resulting acid secretion in the distantly transplanted, denervated pouch

### Comparison of Experimental Gastric Pouches

To fully understand the Ivy pouch, it is essential to compare it with other classic experimental models used to study gastric physiology.

| Pouch Name | Innervation Status | Primary Use | Description |
| :--- | :--- | :--- | :--- |
| **Pavlov Pouch** | Vagally Innervated | To study the cephalic phase and gastric phase of digestion. | Created by retaining the mucosal and muscular connections to the main stomach, preserving the vagus nerve supply. |
| **Heidenhain Pouch** | Vagally Denervated | To study the influence of humoral factors on gastric secretion. | Muscular connections are severed, cutting the vagal supply, but the pouch remains *in situ*. |
| **Ivy Pouch / Farrell Pouch** | Completely Denervated (Transplanted) | To definitively prove humoral transmission (gastrin). | Autotransplanted to a distant site (e.g., mammary gland) to ensure absolutely no neural connections remain. |

### Easy to Remember Mnemonic

To remember the different innervation statuses of the classic experimental pouches, use this mnemonic:
**"Pavlov's Pouch Preserves Parasympathetics, Heidenhain's is Hacked, Ivy's is Isolated."**
*   **P**avlov = **P**reserves (Vagus intact)
*   **H**eidenhain = **H**acked (Vagus cut, but stays in the abdomen)
*   **I**vy = **I**solated (Transplanted far away, totally isolated from nerves)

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
