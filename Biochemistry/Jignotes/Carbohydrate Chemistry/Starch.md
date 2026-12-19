---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 171
---

# Starch

Starch is the major reserve carbohydrate of the plant kingdom and serves as the primary dietary source of [[carbohydrates]] for humans. It is a high-molecular-weight homopolysaccharide (or homoglycan) composed entirely of repeating D-glucose units. 

Abundant dietary sources include potatoes, tapioca, cereals (such as rice and wheat), and legumes. To become fully accessible to human digestive enzymes, starch typically requires cooking, which makes it more soluble.

#### Structural Components of Starch
Starch granules consist of two distinct polymeric components of [[glucose]]: Amylose and Amylopectin. 

> [!warning] Diagram Alert
> structural comparison of amylose and amylopectin showing alpha 1,4 and alpha 1,6 glycosidic linkages

**1. Amylose**
*   Constitutes about **15–20%** of the total starch structure.
*   It is an unbranched, linear polymer of D-glucose residues.
*   The glucose units are connected exclusively by **$\alpha$-1,4 glycosidic bonds**.
*   Structurally, it twists into a helical coil conformation (with six glucose units per turn).
*   Readily soluble in water.

**2. Amylopectin**
*   Constitutes the major bulk of starch, accounting for **80–85%** of its structure.
*   It is a highly branched polymer.
*   The main straight chain consists of glucose units joined by **$\alpha$-1,4 glycosidic linkages**, while the branch points are formed by **$\alpha$-1,6 glycosidic linkages**.
*   Branching occurs at intervals of approximately every **24 to 30 glucose units**.
*   Insoluble in water.

| Feature | Amylose | Amylopectin |
| :--- | :--- | :--- |
| **Percentage in Starch** | 15–20% | 80–85% |
| **Structure** | Linear, unbranched chain | Highly branched chain |
| **Types of Linkages** | $\alpha$-1,4 glycosidic bonds only | $\alpha$-1,4 and $\alpha$-1,6 glycosidic bonds |
| **Branching Frequency** | None | Every 24–30 glucose units |
| **Solubility in Water** | Soluble | Insoluble |

*Mnemonic to remember starch structure:* 
**"Amy Loves Straight lines, Amylo-Pectin Prefers Branches."** 
(Amylose = Straight $\alpha$-1,4 chain; Amylopectin = Branched with $\alpha$-1,6 linkages).

#### Digestion and Absorption
Because it is a large macromolecule, starch must be hydrolyzed into simpler [[monosaccharides]] to be absorbed by the [[intestinal mucosa]].

1.  **Mouth:** Digestion initiates in the oral cavity via salivary alpha-amylase (ptyalin). This enzyme acts randomly on $\alpha$-1,4 glycosidic bonds to break starch down into smaller fragments called dextrins.
2.  **Small Intestine:** The bulk of digestion occurs in the duodenum. Pancreatic alpha-amylase continues the random cleavage of $\alpha$-1,4 linkages.
3.  **End Products of Amylase:** The action of alpha-amylase yields [[maltose]] (a disaccharide), maltotriose (a trisaccharide), and limit dextrins. *Note:* Alpha-amylase cannot cleave the $\alpha$-1,6 bonds at the branch points; thus, the branched remnants are left as limit dextrins.
4.  **Brush Border Enzymes:** Final hydrolysis occurs at the intestinal brush border where enzymes like maltase and isomaltase cleave the remaining bonds to release free glucose molecules for absorption.

#### Laboratory Identification
**Iodine Test**
*   **Principle:** Starch forms a physical adsorption complex with iodine.
*   **Result:** Addition of iodine solution produces a characteristic **deep blue color**.
*   **Temperature Dependence:** The deep blue color disappears upon heating (due to the disruption of the adsorption complex and unwinding of the helical structure) and reappears upon cooling.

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
