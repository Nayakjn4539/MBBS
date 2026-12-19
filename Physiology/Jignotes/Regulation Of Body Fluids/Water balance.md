---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 295
---

# Water balance

### Water Balance and Homeostasis

Steady-state balance within the human body requires that the total amount of water added to the body matches the amount of water lost from the body. Maintaining this balance is critical for regulating the volume, composition, and osmolality of the [[body fluid compartments]]. 

When water input exceeds water output, a state of positive water balance exists, leading to [[hyponatremia]] and reduced body fluid osmolality. Conversely, when water output exceeds water input, a state of negative water balance occurs, leading to [[hypernatremia]] and increased body fluid osmolality. 

> [!warning] Diagram Alert
> flowchart showing the daily inputs of water via diet and metabolism balanced against the daily outputs via urine feces sweat and insensible losses to maintain steady state extracellular fluid volume and osmolality

---

### Sources of Water Gain (Input)

Water is introduced into the body through both exogenous (external) and endogenous (internal) pathways:

1. **Exogenous Water**:
   * **Fluids**: Liquid intake accounts for the largest portion, averaging about 1200 mL/day.
   * **Food**: Water bound within solid foods contributes approximately 1000 mL/day.
   * *Note*: Exogenous intake is highly variable and depends on cultural factors, social habits, and the thirst mechanism triggered by the Adrenal Gland.
2. **Endogenous Water**:
   * Also known as **metabolic water**, this is the water generated internally as a byproduct of [[cellular metabolism]] (e.g., tissue oxidation and ATP production). 
   * It contributes roughly 300 to 500 mL/day to the body fluids.

---

### Sources of Water Loss (Output)

Water leaves the body through multiple routes, broadly categorized into sensible water loss and insensible water loss. 

#### 1. Sensible Water Loss
These are measurable, consciously perceived routes of fluid loss:
* **Urine**: The primary regulated route of water excretion. On average, the kidneys excrete about 1500 mL of water per day. However, depending on the body's hydration status and levels of [[Antidiuretic Hormone]] (ADH), urine volume can vary drastically from 0.5 L/day (maximal antidiuresis) up to 18 L/day (maximal diuresis).
* **Feces**: Normal gastrointestinal excretion accounts for roughly 200 mL/day. In pathologic states like [[Epidemiology & control of acute diarrheal disease|diarrhea]], this volume can increase to several liters, causing severe dehydration and hypovolemia.
* **[[Sweat]]**: Normal obligatory sweating accounts for about 100 mL/day. This volume increases significantly depending on ambient temperature and physical activity.

#### 2. Insensible Water Loss
These are continuous, unmeasurable, and unconscious routes of fluid loss, averaging about 600 to 700 mL/day. 
* **Lungs (Respiratory Evaporation)**: Moisture is continuously lost in exhaled air. The amount depends on the humidity of the inspired air and the respiratory rate. Rapid breathing or dry, cold environments increase respiratory water loss.
* **Skin (Cutaneous Transpiration)**: This is independent of sweat glands and involves the continuous passive diffusion of water through the [[epidermis]]. 

> **Mnemonic**: To easily remember the major routes of water loss, think of **SURF**:
> **S**weat
> **U**rine
> **R**espiration (Insensible water loss)
> **F**eces

---

### Quantitative Breakdown of Daily Water Turnover

The table below illustrates the average daily water turnover in a healthy, resting adult maintaining a perfect steady-state balance of 2500 mL/day.

| Route of Transport | Volume (mL/day) | Type of Balance |
| :--- | :--- | :--- |
| **Water Intake** | | |
| Ingested Liquids | 1200 | Exogenous |
| Ingested Food | 1000 | Exogenous |
| Metabolic Water | 300 | Endogenous |
| **Total Intake** | **2500** | |
| **Water Output** | | |
| Urine | 1500 | Sensible |
| Feces | 200 | Sensible |
| Sweat | 100 | Sensible |
| Insensible Loss (Lungs & Skin) | 700 | Insensible |
| **Total Output** | **2500** | |

---

### Regulation of Water Balance

Of all the intake and output pathways, only two are actively regulated by the body to defend the set point of body fluid osmolality (normally 280-295 mOsm/kg H2O):
1. **Thirst Mechanism**: Regulates exogenous water intake based on neural signals from [[osmoreceptors]] in the hypothalamus.
2. **Renal Water Excretion**: Regulated by the hormonal effector Antidiuretic Hormone (ADH, also known as arginine vasopressin) secreted by the posterior pituitary gland. It dictates how much water the kidneys reabsorb versus how much is lost as urine.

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
