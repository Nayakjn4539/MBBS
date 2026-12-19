---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 463
---
# Dipalmitoyl lecithin

### Dipalmitoyl Lecithin (DPPC)

Dipalmitoyl lecithin, also known as dipalmitoyl phosphatidylcholine (DPPC), is a highly specialized and clinically significant glycerophospholipid belonging to the lecithin family. 

#### Biochemical Structure
*   **Backbone:** Formed by a [[glycerol]] molecule.
*   **Fatty Acids:** The alpha and beta positions (carbons 1 and 2) are esterified to palmitic acid, which is a saturated 16-carbon long-chain fatty acid. 
*   **Polar Head:** The third position features a phosphate group esterified to the quaternary nitrogen base, choline. 
*   **Amphipathic Nature:** Like other [[phospholipids]], it possesses a hydrophilic (polar) head and a hydrophobic (non-polar) dual-fatty-acid tail, allowing it to align efficiently at lipid-water interfaces.

#### Synthesis and Location
*   **Cellular Source:** Synthesized and secreted by type II pneumocytes (also known as granular pneumocytes or type II epithelial cells) located in the [[Anantomical development of lungs|lungs]].
*   **Intracellular Storage:** Stored in specialized structures within these cells called lamellar inclusions.
*   **Release Mechanism:** Secreted into the extracellular fluid lining the [[alveoli]] via exocytosis.

#### Physiological Function: Lung Surfactant
Dipalmitoyl lecithin is the major lipid component of [[lung surfactant]], a complex mixture composed of approximately 90% lipids and 10% surfactant proteins (such as A, B, and C). 

*   **Reduction of Surface Tension:** It acts as a powerful surface-active agent (detergent), significantly reducing the surface tension of the aqueous fluid layer lining the pulmonary alveoli. 
*   **Prevention of Collapse:** By lowering surface tension, it reduces the pressure required to reinflate the alveoli and prevents [[atelectasis]] (alveolar collapse) during expiration.

> [!warning] Diagram Alert
> A cross-sectional view of a pulmonary alveolus showing type II pneumocytes secreting dipalmitoyl lecithin molecules, illustrating how the hydrophilic heads and hydrophobic tails align at the air-liquid interface to reduce surface tension

#### Clinical Significance
##### Respiratory Distress Syndrome (RDS)
Normal lung function is highly dependent on a constant supply of lung surfactant. 
*   **Pathogenesis:** The lungs of premature infants often lack a sufficient number of mature type II pneumocytes to synthesize adequate amounts of dipalmitoyl phosphatidylcholine.
*   **Consequence:** The absence of this [[Pulmonary Surfactant|surfactant]] drastically increases alveolar surface tension, causing the lungs to collapse. 
*   **Clinical Presentation:** This leads to Acute Pulmonary Respiratory Distress Syndrome, a life-threatening condition and a common cause of neonatal morbidity and mortality.

##### Assessment of Fetal Lung Maturity: The L/S Ratio
The relative proportions of lecithin and [[sphingomyelin]] in the [[amniotic fluid]] provide a crucial clinical index of fetal lung maturation.

*   **Developmental Timeline:** During early fetal life (before the 28th week of gestation), the lung primarily synthesizes sphingomyelin. 
*   **Maturation:** As the fetal lungs mature, the synthesis of lecithin (DPPC) sharply increases. 
*   **Clinical Testing:** The Lecithin-sphingomyelin ratio (L/S ratio) is measured from amniotic fluid samples to assess readiness for birth.

| Lecithin-sphingomyelin ratio (L/S Ratio) | Clinical Interpretation |
| :--- | :--- |
| **< 1.5** | Immature lungs; high risk of [[Respiratory distress syndrome]]. |
| **1.5 to 1.9** | Transitional maturity; moderate risk. |
| **$\ge$ 2.0** | Full lung maturity; minimal risk of RDS. |

***

**Mnemonic to remember DPPC Function:**
**DPPC** Keeps **A**lveoli **P**opped & **C**lear!
**D**ipalmitoyl **P**hosphatidyl**C**holine prevents **A**lveolar collapse by reducing **P**ressure and **C**ollapse.

***

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
