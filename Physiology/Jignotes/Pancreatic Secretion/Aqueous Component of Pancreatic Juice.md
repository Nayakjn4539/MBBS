---
status: pending
tags: []
subject: Physiology
topic: Pancreatic Secretion
up: 640
---

# Aqueous Component of Pancreatic Juice

The [[exocrine pancreas]] secretes a highly specialized [[pancreatic juice]] consisting of two main fractions: the enzyme component (synthesized by acinar cells) and the aqueous component. The aqueous component makes up approximately 98% of the total pancreatic secretion. 

#### Source and General Characteristics
*   **Source:** Secreted primarily by the columnar epithelial cells that line the pancreatic ducts.
*   **Volume:** Approximately 1000 to 1500 mL per day in normal adults.
*   **pH:** Highly alkaline, ranging from 8.0 to 8.3.
*   **Osmolarity:** Nearly isotonic with plasma at any rate of formation and flow.

#### Composition of the Aqueous Component
The aqueous component is composed predominantly of water and dissolved [[Normal maintenance fluid and electrolyte requirements|electrolytes]]. The hallmark of this fluid is its exceptionally high bicarbonate concentration.

| Component Type | Specific Ions / Features |
| :--- | :--- |
| **Solvent** | Water (makes up the vast majority of the volume) |
| **Cations** | [[Sodium]] (Na+), [[Potassium]] (K+), [[Calcium]] (Ca++), [[Magnesium]] (Mg++), [[Zinc]] (Zn++) |
| **Anions** | Bicarbonate (HCO3-), Chloride (Cl-), Sulfate (SO4 2-), [[Phosphate]] (HPO4 2-) |

*Note: The concentration of bicarbonate in pancreatic juice can reach up to 113 to 145 mEq/L, which is about five times greater than its concentration in normal [[Blood|blood plasma]] (approx. 24 mEq/L).*

#### Physiological Functions
The vast quantities of alkali (bicarbonate) and water in this secretion serve several critical roles in gastrointestinal physiology:
1. **Neutralization of Acid:** It rapidly neutralizes the highly acidic chyme (containing [[Nitric Acid and Hydrochloric Acid\|hydrochloric acid]]) entering the [[Parts of GI System|duodenum]] from the stomach.
2. **Mucosal Protection:** By neutralizing gastric acid and [[bile acids]], it protects the delicate [[intestinal mucosa]] from acid-peptic damage, thereby preventing the formation of a [[duodenal ulcer]].
3. **Optimization of Enzyme Function:** It establishes a neutral to slightly alkaline pH in the small intestine, which is the optimal pH environment required for the proper function of pancreatic enzymes (such as pancreatic lipase and [[pancreatic amylase]]).
4. **Micellar Solubilization:** The alkaline pH is critical for the proper function of [[bile salts]] and the formation of micelles for lipid assimilation.

#### Mechanism of Secretion
The secretion of the aqueous component by the ductal epithelial cells is an active, transporter-driven process:
1. **Activation:** The hormone [[secretin]] binds to its receptors on the ductal cells, activating adenylate cyclase and increasing intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels.
2. **Chloride Channel Opening:** Elevated cAMP opens the cystic fibrosis transmembrane conductance regulator (CFTR) chloride channels on the apical (luminal) membrane.
3. **Bicarbonate Exchange:** Chloride diffuses into the duct lumen and is then exchanged for intracellular bicarbonate via a chloride-bicarbonate exchanger on the apical membrane, actively pumping HCO3- into the pancreatic duct. 
4. **Osmotic Water Flow:** The transport of negatively charged ions into the lumen draws sodium (Na+) and water into the duct via the paracellular route (tight junctions) to maintain electrical and osmotic equilibrium.

> [!warning] Diagram Alert
> Mechanism of bicarbonate and water secretion from pancreatic ductal cells involving CFTR and Cl-/HCO3- exchangers

**Flow-Rate Dependency:**
As the flow rate of pancreatic juice increases (e.g., after a meal), the concentration of bicarbonate rises significantly while the concentration of chloride reciprocally falls. During low flow rates, more time is available for HCO3- to be reabsorbed back into the cells in exchange for Cl-, meaning resting secretions have higher Cl- and lower HCO3- levels.

#### Regulation of Aqueous Secretion
The secretion of the aqueous component is regulated distinctively from the enzyme component:
*   **Primary Stimulus - Secretin:** The presence of acidic chyme (pH < 4.5 to 5.0) in the duodenum stimulates S cells of the upper small intestine to release the hormone secretin. Secretin is the most potent stimulator for the copious secretion of water and bicarbonate from the pancreatic ducts.
*   **Vagal Stimulation (Cephalic/Gastric Phases):** Parasympathetic stimulation via the vagus nerve (releasing [[acetylcholine]]) primarily stimulates acinar cells to release enzymes, but causes only a very small, fluid-poor secretion of the aqueous phase. 

> **Mnemonic:** To remember the primary role of **S**ecretin: **S**ecretin **S**ends **S**olvent & **S**odium bicarbonate to **S**ave the **S**mall intestine from acid.

#### Clinical Significance
*   **[[Cystic Fibrosis]]:** This disease is caused by a genetic mutation in the CFTR gene (located on chromosome 7). The altered CFTR protein results in a defective or absent chloride channel in the apical membrane of pancreatic duct cells. Without adequate Cl- transport, HCO3- and water cannot follow. The resulting pancreatic secretion becomes highly viscid and thick, leading to ductal obstruction, autodigestion of the [[pancreas]], and severe [[malabsorption syndrome]] due to pancreatic deficiency.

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
