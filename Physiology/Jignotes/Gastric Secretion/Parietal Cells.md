---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 627
---

# Parietal Cells

### Location and Structure
Parietal cells (also known as oxyntic cells) are highly specialized epithelial cells primarily located in the body and fundus of the stomach. They are found in the deeper portions of the [[oxyntic glands]] (gastric glands), situated below the mucous neck cells. 

The ultrastructure of parietal cells dramatically changes based on their secretory state:
*   **Resting State:** The cytoplasm is densely packed with a network of membranous tubules and vesicles known as the tubulovesicular system. 
*   **Active State:** Upon stimulation, the tubulovesicular membranes fuse with the apical plasma membrane. This forms deep, microvilli-lined invaginations called secretory canaliculi, which vastly amplifies the apical surface area and inserts the necessary transport proteins into the membrane. 
*   **Energy Supply:** To support the massive energy requirements of acid secretion, parietal cells are extraordinarily rich in [[mitochondria]].

> [!warning] Diagram Alert
> ultrastructure of a resting versus an active parietal cell showing the fusion of the tubulovesicular system to form secretory canaliculi

### Secretory Products and Their Functions
Parietal cells are responsible for the secretion of two critical components of gastric juice:
1.  **Hydrochloric acid (HCl):** 
    *   Lowers the pH of the gastric lumen to between 1.8 and 3.5.
    *   Provides the optimal acidic environment for the conversion of inactive pepsinogen to active [[pepsin]] (a proteolytic enzyme).
    *   Helps to sterilize ingested meals by killing pathogenic microorganisms.
2.  **[[Vitamin B12|Intrinsic factor]]:** 
    *   A glycoprotein that is absolutely essential for the absorption of vitamin B12 (cobalamin) in the terminal ileum. 

### Mechanism of HCl Secretion (The Proton Pump)
The active secretion of hydrochloric acid allows parietal cells to concentrate H+ ions by more than 1 million-fold compared to the blood (intracellular pH ~7.0 vs. luminal pH ~1.0). The steps are as follows:
1.  **Intracellular Generation of H+ and HCO3-:** Inside the cell, the enzyme carbonic anhydrase catalyzes the hydration of CO2 to form H2CO3, which rapidly dissociates into H+ and HCO3-. Alternatively, water molecules can simply dissociate into H+ and OH-.
2.  **Apical Secretion of H+ and Cl-:** 
    *   H+ is actively extruded into the lumen of the secretory canaliculi in exchange for K+ by the primary active transporter H+-K+ ATPase (the proton pump). 
    *   The K+ brought into the cell passively recycles back into the lumen via a designated potassium channel.
    *   Cl- enters the lumen passively through an apical chloride channel (CLC family).
3.  **Basolateral Exchange:** The HCO3- generated in the first step is transported out of the parietal cell and into the interstitial fluid/blood in exchange for Cl- entering the cell via a basolateral Cl-/HCO3- exchanger. The mass efflux of HCO3- into the venous blood following a meal is responsible for the phenomenon known as the alkaline tide.

> [!warning] Diagram Alert
> mechanism of hcl secretion in the parietal cell showing the apical h+-k+ atpase, basolateral cl-/hco3- exchanger, and the role of carbonic anhydrase

### Regulation of Secretion
The secretion of gastric acid is heavily regulated through a mix of endocrine, paracrine, and neural mechanisms. 

**Stimulators of Acid Secretion (Secretagogues)**
| Secretagogue | Cellular Source | Target Receptor | Second Messenger Pathway |
|---|---|---|---|
| **[[Acetylcholine]] (ACh)** | Vagus nerve & Enteric neurons | M3 muscarinic receptors | Increased intracellular Ca2+ |
| **[[Gastrin]]** | G cells (Gastric Antrum) | CCK2 receptors | Increased intracellular Ca2+ |
| **[[Histamine]]** | ECL cells (Gastric Corpus) | H2 receptors | Increased cAMP |

*   *Synergism:* The interactions of gastrin, acetylcholine, and histamine on the parietal cell are strongly synergistic. They potentiate one another to produce a secretory response that is greater than the sum of their individual effects. Therefore, blocking even one pathway (e.g., using [[H2 receptor antagonists]]) can drastically diminish the total acid output.

> **Mnemonic for Parietal Cell Stimulators:**
> "**HAC**k the Parietal Cell"
> **H**istamine, **A**cetylcholine, **C**CK2 (Gastrin) all trigger acid secretion.

**Inhibitors of Acid Secretion**
*   **[[Somatostatin]]:** Secreted by D cells in the gastric mucosa. It exerts a powerful inhibitory effect directly on parietal cells and also inhibits the release of histamine from ECL cells and gastrin from G cells.
*   **[[Prostaglandins]] (e.g., PGE2):** Bind to their respective receptors on the basolateral membrane and directly inhibit acid secretion.
*   **Autoregulation:** When the pH of the gastric contents drops below 2.0, the high acidity directly stimulates somatostatin release, providing a negative feedback loop to safely shut down further acid secretion.

### Applied Physiology and Clinical Aspects
*   **[[Peptic Ulcer Disease]]:** Occurs when there is an imbalance between aggressive factors (acid, pepsin) and protective mucosal defenses. This is most frequently caused by [[Helicobacter pylori]] infection or the chronic use of NSAIDs (which inhibit protective prostaglandins). 
*   **Pharmacological Management of Ulcers/GERD:** Conditions involving excess acid, such as peptic ulcer disease and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD), are typically treated with [[proton pump inhibitors]] (PPIs like omeprazole) which directly inhibit the H+-K+ ATPase, or H2 receptor antagonists (like cimetidine or ranitidine) which block the action of histamine.
*   **[[Pernicious Anemia]]:** An autoimmune condition characterized by autoantibodies that target and destroy parietal cells. The subsequent loss of intrinsic factor leads to a failure to absorb vitamin B12, eventually causing a severe [[megaloblastic anemia]].
*   **[[Zollinger-Ellison Syndrome]]:** A condition usually caused by a gastrinoma (a gastrin-secreting neuroendocrine tumor, often located in the pancreas). This produces unregulated, continuous hypersecretion of gastric acid, leading to severe and refractory [[peptic ulcers]].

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
