---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 695
---

# Digestion of Carbohydrates

The human diet contains three major classes of [[carbohydrates]]: polysaccharides (primarily [[starch]]), [[disaccharides]] (such as [[sucrose]] and [[lactose]]), and [[monosaccharides]]. Starch consists of both straight-chain polymers of [[glucose]] called amylose (linked by $\alpha$-1,4 bonds) and branched-chain polymers called amylopectin (linked by $\alpha$-1,4 and $\alpha$-1,6 bonds). Because the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] can only absorb monosaccharides, larger carbohydrate molecules must undergo complete physical and chemical digestion.

> [!warning] Diagram Alert
> Schematic diagram showing the breakdown of complex carbohydrates (starch, glycogen) into oligosaccharides and disaccharides by amylase, and finally into monosaccharides at the brush border

#### 1. Luminal Phase of Digestion
The luminal phase of carbohydrate digestion begins in the mouth and is completed in the small intestine, utilizing enzymes secreted by the [[salivary glands]] and the [[exocrine pancreas]].

*   **In the Mouth:**
    *   Digestion begins with the action of salivary amylase (also known as ptyalin).
    *   The optimal pH for this enzyme is 6.7.
    *   Salivary amylase hydrolyzes internal $\alpha$-1,4 glycosidic linkages but spares both $\alpha$-1,6 linkages (branch points) and terminal $\alpha$-1,4 linkages. 
    *   Because food remains in the mouth for a very short time, only about 5% of dietary starches are hydrolyzed before swallowing. 
    *   This enzyme remains partially active in the stomach for a short period because the active site is somewhat protected by the substrate, even in the presence of acidic gastric juice.
*   **In the Small Intestine:**
    *   The majority of luminal digestion takes place here via [[pancreatic amylase]].
    *   Like its salivary counterpart, pancreatic amylase targets internal $\alpha$-1,4 linkages.
    *   The end products of this luminal amylase digestion are exclusively oligosaccharides: the disaccharide [[maltose]], the trisaccharide maltotriose, and branched polymers containing around eight glucose molecules known as alpha-limit dextrins.

#### 2. Brush Border Phase of Digestion
Because amylase cannot completely reduce carbohydrates to absorbable monomers, final digestion takes place on the surface of the [[Absorption of Carbohydrates|enterocytes]] in the small intestine. This process, known as brush border digestion, utilizes specific hydrolases integrated into the apical membrane of the intestinal epithelium to limit the exposure of free sugars to intestinal bacteria.

*Mnemonic for Brush Border Enzymes: **S-I-G-L** (Sugars In Gastrointestinal Lumen)*
*   **S**ucrase
*   **I**somaltase
*   **G**lucoamylase
*   **L**actase

| Enzyme | Specific Substrates | Catalytic Function / Bonds Cleaved | End Products |
| :--- | :--- | :--- | :--- |
| **Sucrase** | Sucrose, Maltose, Maltotriose | Cleaves $\alpha$-1,4 bonds | Glucose, [[Fructose]] |
| **[[Digestion of Carbohydrates\|Isomaltase]]** | Alpha-limit dextrins, Maltose, Maltotriose | Cleaves $\alpha$-1,4 bonds AND $\alpha$-1,6 bonds | Glucose |
| **Glucoamylase** | Maltose, Maltotriose | Cleaves $\alpha$-1,4 bonds | Glucose |
| **Lactase** | Lactose | Cleaves $\beta$-1,4 bonds | Glucose, [[Galactose]] |

*(Data derived from physiological properties of brush border carbohydrate hydrolases.)*

**Key Concept for Isomaltase:** Isomaltase (also referred to as $\alpha$-dextrinase) is critical for starch digestion because it is the *only* enzyme capable of cleaving the $\alpha$-1,6 bonds found at the branch points of alpha-limit dextrins.

#### 3. Undigested Carbohydrates
Certain carbohydrate polymers of vegetable origin, commonly known as dietary fiber, cannot be digested by human enzymes. 
*   These fibers pass undigested into the large intestine.
*   In the colon, the microbiota (colonic bacteria) metabolize these fibers through a process called fermentation.
*   This fermentation salvages their caloric value by producing short-chain fatty acids (such as acetate, propionate, and butyrate), which are subsequently absorbed and utilized by colonocytes for energy.

#### Clinical Application: Carbohydrate Malabsorption
**[[Lactose Intolerance]]:**
*   **Pathophysiology:** Caused by a normal developmental decline in the expression of lactase by enterocytes, making it a common condition in specific ethnic groups (e.g., Asians, African Americans, and Hispanics).
*   **Mechanism:** Because the intestine cannot digest lactose, the sugar remains in the intestinal lumen. 
*   **Symptoms:** The unabsorbed lactose creates a high osmotic load, leading to water retention in the gut, which causes abdominal cramping, gas, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Treatment:** Patients benefit from dietary avoidance or the oral administration of bacterially derived lactase enzymes prior to the ingestion of dairy products.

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
