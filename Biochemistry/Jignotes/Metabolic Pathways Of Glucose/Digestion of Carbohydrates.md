---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 284
---

# Digestion of Carbohydrates

Dietary carbohydrates primarily consist of polysaccharides (such as [[starch]], [[glycogen]], and [[cellulose]]), [[disaccharides]] (such as [[sucrose]], [[lactose]], and [[maltose]]), and small amounts of [[monosaccharides]] (such as [[glucose]] and [[fructose]]). Because only monosaccharides can be absorbed by the [[intestinal mucosa]], complex carbohydrates must be hydrolyzed into simple sugars.

> [!warning] Diagram Alert
> flowchart showing the stepwise breakdown of dietary starch and disaccharides into monosaccharides in the mouth, stomach, and small intestine

#### 1. Digestion in the Mouth
Digestion of carbohydrates begins in the [[oral cavity]]. 
*   **Enzyme:** Salivary alpha-amylase (also known as ptyalin) is secreted by the [[salivary glands]].
*   **Action:** During mastication, it acts briefly on dietary starch and glycogen by randomly cleaving internal **$\alpha$-(1 $\rightarrow$ 4) glycosidic bonds**.
*   **Products:** This partial hydrolysis produces a mixture of smaller branched and unbranched oligosaccharides known as dextrins.

#### 2. Digestion in the Stomach
Carbohydrate digestion halts temporarily in the stomach.
*   **Reason:** The high acidity (low pH) of gastric juice denatures and inactivates salivary alpha-amylase.
*   **Result:** No significant digestion of carbohydrates occurs here.

#### 3. Digestion in the Small Intestine
The small intestine is the principal site of carbohydrate digestion, which occurs in two distinct phases: the luminal (pancreatic) phase and the mucosal (brush-border) phase.

**A. Pancreatic Phase (Luminal Digestion)**
*   When the acidic chyme reaches the [[Parts of GI System|duodenum]], it is neutralized by bicarbonate secreted by the [[pancreas]].
*   **Enzyme:** Pancreatic alpha-amylase.
*   **Action:** It continues the breakdown of dextrins by cleaving remaining $\alpha$-(1 $\rightarrow$ 4) bonds.
*   **Products:** This yields a mixture of maltose, isomaltose, and alpha-limit dextrins (small oligosaccharides containing 3 to 5 glucose units with an $\alpha$-(1 $\rightarrow$ 6) branch point).

**B. Intestinal Phase (Brush-Border Digestion)**
The final digestive processes occur at the mucosal lining of the upper jejunum and duodenum. 
*   **Enzymes:** A group of disaccharidases and oligosaccharidases located as transmembrane proteins on the brush-border membrane of [[Absorption of Carbohydrates|enterocytes]]. 

**Mnemonic to remember brush border enzymes:** **"SLIM-T"**
*   **S**ucrase
*   **L**actase
*   **I**somaltase
*   **M**altase
*   **T**rehalase

| Enzyme | Substrate | Target Bond | End Products |
| :--- | :--- | :--- | :--- |
| **Sucrase** | Sucrose | $\alpha$-(1 $\rightarrow$ 2) bond | Glucose + Fructose |
| **Lactase** ($\beta$-galactosidase) | Lactose (milk sugar) | $\beta$-(1 $\rightarrow$ 4) bond | Glucose + [[Galactose]] |
| **Maltase** | Maltose and Maltotriose | $\alpha$-(1 $\rightarrow$ 4) bond | 2 Glucose molecules |
| **[[Digestion of Carbohydrates\|Isomaltase]]** | Isomaltose & alpha-limit dextrins | $\alpha$-(1 $\rightarrow$ 6) bond | Glucose |
| **Trehalase** | [[Disaccharides#Trehalose\|Trehalose]] (found in mushrooms) | $\alpha$-(1 $\rightarrow$ 1) bond | 2 Glucose molecules |

*(Note: Sucrase and isomaltase exist as a single functional protein called the sucrase-isomaltase complex. Maltase is part of the maltase-glucoamylase complex).*

#### 4. Indigestible Carbohydrates (Dietary Fiber)
*   Certain carbohydrates, predominantly cellulose, cannot be digested by human enzymes.
*   **Reason:** Humans lack the enzyme cellulase required to hydrolyze the **$\beta$-(1 $\rightarrow$ 4) glycosidic linkages** found in cellulose. 
*   **Fate:** These unabsorbed carbohydrates pass into the large intestine as dietary fiber, where they provide bulk to the stool, improve bowel motility, and are partially fermented by intestinal microflora.

#### 5. Clinical Correlations
**[[Lactose Intolerance]]**
*   **Pathophysiology:** Caused by an inherited or age-dependent deficiency of the brush-border enzyme lactase. 
*   **Mechanism:** Undigested lactose cannot be absorbed and passes into the large intestine. Because it is osmotically active, it draws water from the intestinal mucosa into the lumen, causing osmotic diarrhea.
*   **Bacterial Fermentation:** Intestinal bacteria ferment the accumulated lactose, producing large volumes of $CO_2$ and $H_2$ gas. This leads to flatulence, bloating, and severe abdominal cramps.
*   **Treatment:** Elimination of dairy products or adherence to a lactose-free diet.

**Sucrase-Isomaltase Deficiency**
*   **Pathophysiology:** A rare genetic defect leading to an intolerance of ingested sucrose. The clinical presentation is highly similar to lactose intolerance but is triggered specifically by sucrose-containing foods or juices.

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
