---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 42
---

# Simple diffusion

### Simple Diffusion (Passive Diffusion)

**Definition and Core Concept**
Simple diffusion (also known as passive diffusion) is a fundamental cellular transport mechanism defined as the movement of solute particles from an environment of higher concentration to one of lower concentration. The primary goal of this process is to achieve a uniform concentration throughout the system.
*   The primary driving force for this transport is the concentration gradient (or pressure gradient in the case of gases).
*   Movement continues down the gradient until a state of dynamic equilibrium is reached. At equilibrium, equal numbers of particles move randomly in all directions, rendering the net diffusion to zero.

> [!warning] Diagram Alert
> mechanism of simple diffusion across a lipid bilayer showing solutes moving down their concentration gradient until equilibrium is reached

**Key Characteristics of Simple Diffusion**
*   **Energy Requirement:** It is a completely passive process, meaning it does not require any metabolic energy or [[adenosine triphosphate]] to operate.
*   **Protein Assistance:** Unlike [[facilitated diffusion]] or [[active transport]], simple diffusion does *not* require the assistance of any carrier protein or transport protein.
*   **Directionality:** It operates unidirectionally down the gradient until equilibrium is attained. 
*   **Speed:** It is a relatively slow process when compared to carrier-mediated transport like facilitated diffusion.
*   **Media:** Diffusion can occur in true solutions, colloidal solutions, and across any permeable membrane whose pores allow free passage of the diffusing particles.

**Factors Affecting the Rate of Simple Diffusion**
The rate at which a solute passively enters a cell is proportional to several factors:
*   **Lipid Solubility:** The rate of entry is highly proportional to the solubility of the solute in the hydrophobic core of the [[plasma membrane]].
*   **Concentration Gradient:** The steeper the gradient across the membrane, the faster the diffusion.
*   **Particle Size:** Smaller particles diffuse faster than larger, bulkier ones.
*   **Temperature:** The greater the temperature of the system, the higher the rate of diffusion.
*   **Phase of Matter:** Diffusion is inherently more rapid in gases than in liquids.
*   **Permeability Coefficient:** Net diffusion relies heavily on the specific permeability coefficient of the membrane for that particular substance.
*   **Electrostatic Forces:** Protein cations and calcium ions within the plasma membrane electrostatically impede the diffusion of cations (positively charged ions) and enhance the diffusion of anions (negatively charged ions). *For example:* The diffusion rate of chloride far exceeds that of [[potassium]], despite them having similar effective diameters.

> **Mnemonic:** To easily remember the primary factors affecting the rate of simple diffusion, remember: **S**ome **T**hings **P**ass **C**ells **S**lowly
> *   **S**ize of particles
> *   **T**emperature
> *   **P**ermeability coefficient / Phase of matter
> *   **C**oncentration gradient
> *   **S**olubility in lipids

**Clinical and Physiological Applications**
Simple diffusion is responsible for the transport of various vital substances and waste products across biological membranes.

| Application Category | Specific Biological Examples |
| :--- | :--- |
| **Gaseous Exchange** | The exchange of respiratory gases like oxygen and carbon dioxide in the [[Anantomical development of lungs\|lungs]] (alveoli) and peripheral tissues occurs exclusively via simple diffusion. |
| **Nutrient Absorption** | Absorption of specific nutrients in the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]], including [[pentoses]], certain minerals, and water-soluble vitamins. |
| **Waste Excretion** | The passage and renal absorption of metabolic waste products, notably [[ammonia]] and urea, within the renal tubules. |
| **General Membrane Transport** | Water, ions, and various small uncharged molecules pass largely by simple diffusion through the plasma membrane of most cells. |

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
