---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 624
---

# Structure of Gastric Glands

### General Organization of Gastric Glands

The gastric mucosa is characterized by numerous deep invaginations known as gastric pits (foveolae gastricae). These pits extend into the underlying lamina propria and branch into one or more tubular gastric glands. Based on their anatomical location and histological structure, the gastric glands are classified into three major types: cardiac glands, [[oxyntic glands]] (main gastric glands), and [[pyloric glands]]. 

> [!warning] Diagram Alert
> structural organization of the gastric mucosa showing gastric pits and the cellular composition of a typical oxyntic gland

---

### Types of Gastric Glands

#### 1. Cardiac Glands
*   **Location:** Found in the narrow region of the stomach immediately surrounding the esophagogastric junction (the cardia).
*   **Structure:** Simple, branched tubular glands that are often coiled.
*   **Primary Function:** Primarily composed of mucus-secreting cells. They secrete a copious amount of alkaline mucus which provides lubrication for the arriving food bolus and protects the esophageal lining from gastric acid reflux.

#### 2. Oxyntic Glands (Main Gastric Glands)
*   **Location:** Distributed heavily throughout the gastric fundus and the body of the stomach, making up approximately 80% of the stomach's proximal glandular territory.
*   **Structure:** These are straight, tubular glands. Each gland consists of an opening into the gastric pit called the **isthmus**, a narrow **neck**, and a deep **base** (or fundus).
*   **Cellular Composition:**
    *   **Surface Mucous Cells:** Line the surface of the gastric mucosa and the upper portion of the gastric pits. They secrete a thick, insoluble, alkaline mucus layer (gel-like mucosal barrier) rich in bicarbonate that protects the gastric epithelium from acid-peptic digestion.
    *   **Mucous Neck Cells:** Located in the narrow neck region. They secrete a thinner, more soluble mucus compared to the surface cells.
    *   **[[Parietal Cells]] (Oxyntic Cells):** Highly specialized cells situated predominantly in the neck and upper body of the gland. They are responsible for secreting [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) and [[Vitamin B12|intrinsic factor]] (essential for vitamin B12 absorption). 
        *   *Ultrastructural Specialization:* In the resting state, they contain an extensive intracellular tubulovesicular system. Upon activation, these vesicles fuse with the apical membrane to form deep intracellular canaliculi lined with [[microvilli]], massively increasing the surface area for the $H^+,K^+$-ATPase (proton pump) to secrete acid. They are packed with [[mitochondria]] to supply the vast energy required for acid transport.
    *   **[[Chief Cells]] (Peptic Cells):** Located predominantly in the basal regions of the gland. They synthesize and secrete the inactive proenzyme pepsinogen and gastric lipase. In the highly acidic environment of the stomach lumen, pepsinogen is cleaved into the active proteolytic enzyme, [[pepsin]].
    *   **Enterochromaffin-like cells (ECL cells):** Specialized neuroendocrine cells that secrete [[histamine]], a potent paracrine stimulator of parietal cells.

#### 3. Pyloric Glands
*   **Location:** Found in the distal 20% of the stomach, specifically in the gastric antrum and the pylorus.
*   **Structure:** They have deeper gastric pits and shorter, more highly coiled and branched glandular secretory portions compared to oxyntic glands.
*   **Cellular Composition:**
    *   **Mucous Cells:** Similar to the mucous neck cells, they are the predominant cell type here, secreting protective mucus and small amounts of pepsinogen. 
    *   **G Cells:** Abundant endocrine cells situated in the mid-portion of the glands. They synthesize and secrete the hormone [[gastrin]] into the bloodstream, which is a major stimulator of gastric acid secretion.
    *   **D Cells:** Endocrine cells that secrete [[somatostatin]], a hormone that provides negative feedback inhibition by suppressing the release of gastrin, histamine, and hydrochloric acid.
    *   *Note:* Pyloric glands contain almost no parietal cells.

---

### Summary of Gastric Gland Cells and Their Secretory Products

| Cell Type | Primary Location | Secretory Product | Principal Function |
| :--- | :--- | :--- | :--- |
| **Surface Mucous Cells** | Entire gastric mucosa (surface and pits) | Viscid mucus, Bicarbonate | Forms a protective mucosal barrier against acid and friction. |
| **Mucous Neck Cells** | Neck of oxyntic glands | Soluble mucus | Lubrication of gastric contents. |
| **Parietal Cells** | Body/neck of oxyntic glands | Hydrochloric acid (HCl), Intrinsic factor | Sterilizes meal, activates pepsinogen; essential for Vitamin B12 absorption. |
| **Chief Cells** | Base of oxyntic glands | Pepsinogen, Gastric lipase | Initiates protein and lipid digestion. |
| **ECL Cells** | Base of oxyntic glands | Histamine | Paracrine stimulation of gastric acid secretion. |
| **G Cells** | Pyloric glands (Antrum) | Gastrin | Endocrine stimulation of parietal cells and ECL cells. |
| **D Cells** | Pyloric glands (Antrum), Oxyntic glands | Somatostatin | Paracrine inhibition of gastric secretion (negative feedback). |

---

### Easy-to-Remember Mnemonics

**For remembering Parietal vs. Chief Cell functions:**
*   **C**hief cells produce **C**hewing-gum proteins (**C**hief = Pepsinogen).
*   **P**arietal cells produce **P**rotons (HCl) and **P**ernicious anemia factor (Intrinsic factor).

**For remembering the Endocrine Cells of the Stomach:**
*   **G**astrin comes from **G** cells.
*   **H**istamine comes from **H**alf-ECL (**ECL cells**).
*   **S**omatostatin comes from **D** cells (**S**tops **D**igestion).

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
