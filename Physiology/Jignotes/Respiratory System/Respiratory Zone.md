---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 523
---

# Respiratory Zone

### Functional Anatomy of the Respiratory Zone
The respiratory zone is the terminal portion of the respiratory tract specifically designed for the critical function of gas exchange between inhaled air and the blood. According to the Weibel model of airway branching, the respiratory zone encompasses the last 7 airway generations (generations 17 through 23), following the conducting airways. 

#### Components of the Respiratory Zone
*   **Respiratory bronchioles**: Transitional structures that mark the beginning of the respiratory zone. They possess occasional [[alveoli]] budding from their walls.
*   **Alveolar ducts**: Tubular conduits that are entirely lined by alveoli.
*   **Alveolar sacs**: Blind-ended terminal clusters of alveoli.
*   **Alveoli**: The primary anatomical and functional units of gas exchange. A healthy adult has approximately 500 million alveoli, which collectively create a massive surface area of about 70 mÂ². 

> [!warning] Diagram Alert
> flowchart showing the sequence of the respiratory tree branching from respiratory bronchioles down to alveolar ducts, alveolar sacs, and individual alveoli

### Cells of the Alveolar Airways (Pneumocytes)
The walls of the alveoli are primarily lined by two specialized types of [[Simple diffusion|epithelial cells]], supported by resident immune cells. 

| Feature | Type I Pneumocytes | Type II Pneumocytes |
| :--- | :--- | :--- |
| **Shape/Morphology** | Large, flat, squamous cells | Small, cuboidal cells |
| **Surface Area Coverage** | Represent ~50% of the total cell number but cover **96% - 98%** of the alveolar surface area | Represent ~50% of the total cell number but cover only **2% - 4%** of the alveolar surface area |
| **Primary Function** | Provide a remarkably thin barrier to facilitate rapid gas exchange | Production and secretion of [[pulmonary surfactant]] (stored in lamellar bodies) |
| **Regeneration** | Terminally differentiated; incapable of cellular division | Serve as [[Haematopoetic Stem cell transplantation\|stem cells]]; can proliferate and differentiate into new Type I pneumocytes to repair injury |

#### Other Important Cells
*   **Alveolar Macrophages**: Often referred to as "dust cells," these are modified immune cells belonging to the [[mononuclear phagocyte system]]. They patrol the alveolar surface, phagocytizing inhaled debris, particles, and pathogens. They also assist in recycling degraded surfactant.

*Mnemonic for Alveolar Cells:*
**"One for Oxygen, Two for Tension"**
*   Type **I** cells = **O**xygen exchange (extremely thin to allow diffusion).
*   Type **II** cells = Surface **T**ension reduction (secretes surfactant).

### The Respiratory Membrane (Alveolocapillary Barrier)
The respiratory membrane is the extremely thin structural barrier (less than 1 Âµm thick) separating the alveolar air from the blood in the pulmonary capillaries. It facilitates rapid [[diffusion]] of oxygen and carbon dioxide and consists of the following layers:
1.  A fluid layer containing pulmonary surfactant.
2.  The alveolar epithelium (predominantly Type I pneumocytes).
3.  An interstitial space containing the fused basal laminae of the epithelial and endothelial cells.
4.  The capillary endothelium.

### Key Physiological Characteristics
*   **Low Resistance & High Volume**: Although the individual terminal airways are microscopic in diameter, their massive parallel branching results in a huge aggregate cross-sectional area. Because of this, airway resistance in the respiratory zone is virtually zero. This zone contains the largest volume of gas in the lung (about 2500 mL at functional residual capacity).
*   **Role of Pulmonary Surfactant**: Produced by Type II pneumocytes, this complex composed heavily of dipalmitoylphosphatidylcholine (lecithin) significantly lowers alveolar surface tension. This prevents alveolar collapse during expiration and greatly reduces the [[work of breathing]].

### Applied Physiology & Clinical Correlations
*   **[[Emphysema]]**: A condition characterized by the destruction of alveolar walls. This leads to a severe reduction in the respiratory membrane surface area available for gas exchange, resulting in [[hypoxia]]. 
*   **Hyaline Membrane Disease / [[Acute Respiratory Distress Syndrome|Infant Respiratory Distress Syndrome]]**: Caused by a developmental deficiency of pulmonary surfactant in premature infants. The lack of surfactant causes excessively high alveolar surface tension, leading to widespread alveolar collapse (atelectasis) and respiratory failure.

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
