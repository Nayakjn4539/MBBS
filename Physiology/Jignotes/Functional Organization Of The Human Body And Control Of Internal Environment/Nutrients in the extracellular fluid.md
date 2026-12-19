---
status: pending
tags: []
subject: Physiology
topic: Functional Organization Of The Human Body And Control Of Internal Environment
up: 4
---

# Nutrients in the extracellular fluid

### Origin of Nutrients in the Extracellular Fluid

The [[extracellular fluid]] (ECF) serves as the "internal sea" of the body, providing essential nutrients and oxygen to all living cells. Multiple organ systems work continuously to replenish these nutrients as they are consumed by cellular [[Cellular Metabolism|metabolism]].

#### 1. The Respiratory System
*   **Nutrient Provided:** Oxygen ($O_2$)
*   **Mechanism of Uptake:**
    *   Each time [[blood]] circulates through the body, a portion flows through the [[Anantomical development of lungs|lungs]].
    *   Oxygen is picked up from the air within the [[alveoli]].
    *   The alveolar membrane separating the alveoli from the lumen of the pulmonary capillaries is extremely thin (only **0.4 to 2.0 micrometers** thick).
    *   This minimal thickness allows for the rapid, passive [[diffusion]] of oxygen by molecular motion directly into the blood, enriching the extracellular fluid.

#### 2. The Gastrointestinal Tract (GIT)
*   **Nutrients Provided:** [[Carbohydrates]], [[fatty acids]], [[amino acids]], water, and dissolved [[Normal maintenance fluid and electrolyte requirements|electrolytes]].
*   **Mechanism of Uptake:**
    *   A large fraction of the [[cardiac output]] is directed through the vessels supplying the walls of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
    *   As food is broken down by digestive enzymes, the resulting dissolved nutrients are absorbed from ingested food across the intestinal epithelium directly into the blood and lymphatics.
    *   These nutrients then become a vital component of the circulating extracellular fluid.

#### 3. The Liver and Metabolic Organs
*   **Nutrient Processing and Storage:**
    *   Not all substances absorbed from the gastrointestinal tract are in a form immediately usable by the body's cells. The liver plays a critical intermediary role. 
    *   Nonfat, water-soluble nutrients (e.g., carbohydrates and amino acids) are transported via portal venous blood to the hepatic sinusoids.
    *   Hepatocytes (liver cells) absorb, temporarily store, and perform chemical intermediary processing on these nutrients to convert them into usable forms.
    *   Other tissuesâ€”such as adipose tissue, kidneys, and various endocrine glandsâ€”also help modify or store absorbed substances until they are needed.
*   **Detoxification:**
    *   The liver is essential for the detoxification and removal of ingested drugs, chemicals, and metabolic waste products.
    *   Many of these waste products are secreted into the [[bile]] to be eventually eliminated in the feces, ensuring the extracellular fluid remains non-toxic and homeostatically balanced.

> [!warning] Diagram Alert
> flowchart showing the contribution of the respiratory system gastrointestinal tract and liver to the nutrient composition of the extracellular fluid

### Summary of Nutrient Origins

| Organ System | Primary Nutrients/Substances Added to ECF | Key Functional Structures | Primary Mechanism of Uptake |
| :--- | :--- | :--- | :--- |
| **Respiratory System** | Oxygen | Alveoli, Pulmonary capillaries, Alveolar membrane | Simple diffusion |
| **Gastrointestinal Tract** | Carbohydrates, Amino acids, Fatty acids | Intestinal epithelium, Intestinal villi | [[Active transport]], [[Facilitated diffusion]], [[Osmosis]] |
| **Liver** | Processed Metabolites (e.g., [[Glucose]] from glycogen) | Hepatic sinusoids, Hepatocytes | Enzymatic conversion, metabolic processing |

*Mnemonic to remember the main systems replenishing the ECF nutrients:*
**"R.G.L. - Really Good Life"**
*   **R**espiratory System (Oxygen)
*   **G**astrointestinal Tract (Macronutrients)
*   **L**iver (Metabolic processing & Detoxification)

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
