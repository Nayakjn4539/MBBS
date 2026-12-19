---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 661
---

# Mechanism of Intestinal Secretion

Intestinal secretion (also known as succus entericus) is vital for the proper mixing, digestion, and absorption of nutrients. The daily secretion from the small intestine varies from 1 to 2 liters. It is isotonic with blood plasma, watery, and highly alkaline with a pH of approximately 8.0. 

#### Composition of Intestinal Secretion
The secretion consists of 98.5% water and 1.5% solids. 

| Component Category | Key Constituents | Primary Function |
| :--- | :--- | :--- |
| **Inorganic Ions** | [[Bicarbonate Buffer\|Bicarbonate]] (HCO3−), Cl−, PO4 3−, SO4 2−, Na+, K+, Ca2+, Mg2+ | Maintains an alkaline pH to neutralize acidic chyme and provides an optimal environment for enzyme activity. |
| **Mucus** | Mucin | Protects the intestinal epithelium from acid and physical damage, lubricates the chyme for smooth passage, and traps bacteria. |
| **Digestive Enzymes** | Enterokinase, Maltase, Sucrase, Lactase, Peptidases, Nucleotidases | Completes the final stages of carbohydrate, protein, and nucleic acid digestion at the brush border. |

#### Cellular Mechanisms of Secretion
Secretion primarily occurs in the [[Crypts of Lieberkühn]], which are deep glandular invaginations located between the intestinal villi. 

1. **Chloride Secretion (Primary Driver):** The active secretion of chloride ions (Cl−) is the primary driver of intestinal fluid secretion. Cl− is transported across the apical membrane of the enterocyte into the intestinal lumen via the cystic fibrosis transmembrane conductance regulator (CFTR channel).
2. **Sodium and Water Movement:** The accumulation of negatively charged Cl− in the lumen creates an electrical gradient that draws sodium ions (Na+) passively through the paracellular tight junctions into the lumen. The resulting osmotic gradient pulls water into the lumen, creating an isotonic, watery secretion.
3. **Bicarbonate Secretion:** In the [[Parts of GI System|duodenum]], Brunner's glands secrete a thick, alkaline mucus. Additionally, epithelial cells secrete bicarbonate (HCO3−) via Cl−/HCO3− antiporters to aggressively neutralize highly acidic gastric chyme emptying from the stomach.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular mechanism of intestinal secretion showing basolateral uptake of Cl-, apical CFTR channel secretion of Cl-, and paracellular movement of Na+ and H2O

#### Regulation of Intestinal Secretion
Intestinal secretion is finely tuned by neurocrine, paracrine, and endocrine pathways that respond to the presence of food. 

**Mnemonic to remember major stimulators of intestinal secretion: "VAPS"**
*   **V** - Vagus nerve / Vasoactive Intestinal Polypeptide (VIP)
*   **A** - [[Acetylcholine]] (ACh)
*   **P** - [[Prostaglandins]]
*   **S** - [[Serotonin]]

*   **Neural Regulation:** 
    *   The [[Enteric nervous system]] (specifically the submucosal plexus) contains secretomotor neurons that stimulate the secretion of water, electrolytes, and mucus.
    *   Vagal stimulation (parasympathetic) via the release of Acetylcholine increases intestinal secretion.
*   **Hormonal and Paracrine Regulation:**
    *   Vasoactive intestinal polypeptide (VIP) is a potent stimulator of intestinal secretion. It increases intracellular cAMP, heavily driving electrolyte and water secretion.
    *   Serotonin and Prostaglandins act as powerful local paracrine signals to stimulate fluid secretion.
*   **Local Luminal Stimuli:** Tactile stimulation or deformation of the mucosa, along with intestinal distention by chyme, triggers local intrinsic reflexes that increase secretion. 

#### Applied Physiology
*   **Secretory Diarrhea (Cholera):** Cholera toxin irreversibly activates adenylate cyclase in the enterocytes, leading to massively increased intracellular cAMP concentrations. This continuously holds open the CFTR channel, causing profuse active secretion of Cl− and HCO3−, followed by massive paracellular water and Na+ loss, resulting in life-threatening watery diarrhea.
*   **VIPoma:** A neuroendocrine tumor secreting excess VIP causes massive intestinal secretion, leading to profound watery diarrhea, hypokalemia, and hypotension.
*   **[[Cystic Fibrosis]]:** Mutations in the CFTR channel result in defective Cl− secretion. Because fluid secretion is impaired, intestinal contents can become abnormally dehydrated and viscous, sometimes leading to severe intestinal obstruction.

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
