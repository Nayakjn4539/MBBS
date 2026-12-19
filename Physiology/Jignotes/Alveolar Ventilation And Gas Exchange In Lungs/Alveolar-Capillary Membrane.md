---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 543
---

# Alveolar-Capillary Membrane

The alveolar-capillary membrane, also known as the respiratory membrane or pulmonary membrane, is the highly specialized, ultrathin barrier separating alveolar air from pulmonary capillary blood. It is exquisitely designed to optimize the [[diffusion]] of oxygen and carbon dioxide between the lungs and the bloodstream.

#### Layers of the Alveolar-Capillary Membrane
Gas molecules must traverse several distinct anatomical layers to move between the alveolus and the red blood cell. From the alveolar lumen to the capillary lumen, these layers include:
1. **Fluid layer**: Lines the alveolus and contains [[pulmonary surfactant]], which reduces surface tension and prevents alveolar collapse.
2. **Alveolar epithelium**: A single layer of highly attenuated epithelial cells, primarily composed of Type I pneumocytes.
3. **Epithelial basement membrane**: A supportive extracellular matrix layer directly beneath the alveolar epithelium.
4. **Interstitial space**: A very thin space between the epithelial and endothelial layers.
5. **Capillary basement membrane**: Often fuses tightly with the epithelial basement membrane to minimize the total diffusion distance.
6. **Capillary endothelium**: A single layer of endothelial cells forming the wall of the pulmonary capillary.

> **Mnemonic for the Layers:** **F**at **E**lephants **B**reak **I**ce **B**efore **E**ating.
> **F**luid (surfactant) âž” **E**pithelium (alveolar) âž” **B**asement membrane (epithelial) âž” **I**nterstitial space âž” **B**asement membrane (capillary) âž” **E**ndothelium (capillary).

> [!warning] Diagram Alert
> cross-sectional view of the alveolar-capillary membrane showing the 6 distinct layers extending from the alveolar air space down to the red blood cell inside the pulmonary capillary

#### "Thin" vs. "Thick" Portions of the Membrane
*   **Thin side:** The gas-exchange barrier is minimized where the epithelial basement membrane and capillary basement membrane fuse, effectively obliterating the interstitial space. This creates an optimally short path for gas diffusion.
*   **Thick side:** In certain regions, the interstitial space is expanded by accumulations of elastin, [[Alveolar-Capillary Membrane|collagen]], and matrix components. This side provides structural support to the alveoli and serves as a potential compartment for fluid accumulation during pathologies like [[Hemodynamic Pulmonary Edema\|pulmonary edema]].

#### Cellular Composition of the Alveolar Epithelium
The alveolar epithelium consists of distinct cell types that maintain the physical integrity and physiological function of the membrane:
*   **Type I epithelial cells (Type I Pneumocytes):** Large, flat, squamous cells that comprise roughly 1:1 in cell number with Type II cells, but stretch enormously to cover 96% to 98% of the alveolar surface area. Their exceedingly thin cytoplasm makes them the primary site for gas exchange.
*   **Type II epithelial cells (Type II Pneumocytes):** Cuboidal cells that synthesize and secrete pulmonary surfactant (stored in lamellar bodies) to prevent alveolar collapse. They also act as vital progenitor cells for alveolar repair following injury.
*   **Alveolar macrophages**: Mobile phagocytic cells ("dust cells") that patrol the epithelial surface to clear inhaled debris, bacteria, and foreign antigens.

#### Structural and Functional Characteristics
| Characteristic | Description & Physiological Significance |
| :--- | :--- |
| **Thickness** | The overall thickness of the membrane is astonishingly thin, typically ranging from 0.2 to 0.6 Âµm. This minimal distance ensures rapid and efficient gas equilibration. |
| **Total Surface Area** | The total surface area of the respiratory membrane is immense, approximately 70 square meters in a normal adult. This massive surface area acts like a giant sheet to maximize diffusion capacity. |
| **Capillary Network** | The pulmonary capillaries form such a dense and continuous network around the alveoli that blood flow is often described as a "sheet of flowing blood" rather than flow through individual microscopic tubes. |

#### Factors Affecting Gas Diffusion Across the Membrane
According to the principles of diffusion, the movement of gases across the alveolar-capillary membrane depends on several key physiological variables:

1. **Surface Area**: Directly proportional to the rate of diffusion.
   *   *Decreased by:* [[Emphysema]] (due to alveolar wall destruction), lung resection, or chronic smoking.
2. **Membrane Thickness**: Inversely proportional to the rate of diffusion.
   *   *Increased by:* Pulmonary edema (excess fluid in the interstitial space) or pulmonary fibrosis (fibrotic scarring of the interstitium).
3. **Pressure Gradient**: The difference in partial pressure between the alveolar gas and capillary blood drives diffusion.
   *   *Example:* The gradient for oxygen is the alveolar PO2 (100 mmHg) minus the pulmonary capillary PO2 (40 mmHg), providing a net driving pressure of 60 mmHg for oxygen uptake into the blood.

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
