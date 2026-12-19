---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 286
---

# Total body water

### Distribution of Total Body Water

Total body water (TBW) constitutes approximately 60% of the total body weight in a healthy adult (amounting to roughly 42 liters in a standard 70-kg individual). This water is distributed across specific anatomical and physiological fluid compartments. 

> [!warning] Diagram Alert
> block diagram showing the 60-40-20 rule for total body water distribution into intracellular and extracellular fluid compartments

*   **Intracellular fluid (ICF):** The fluid contained within the body's cells. It comprises **2/3 of TBW** (approximately 28 liters or 40% of total body weight).
*   **[[Extracellular fluid]] (ECF):** The fluid surrounding the cells. It comprises **1/3 of TBW** (approximately 14 liters or 20% of total body weight). The ECF is further subdivided into:
    *   **Interstitial fluid:** The fluid bathing the tissue cells, accounting for about **15%** of total body weight.
    *   **Blood plasma:** The fluid portion of the blood, accounting for about **5%** of total body weight.
    *   *Note:* Transcellular fluids (e.g., cerebrospinal fluid, synovial fluid) constitute a very small, specialized percentage of total body fluids.

> **Mnemonic:** Remember the **60-40-20 Rule** for fluid distribution percentages relative to total body weight:
> *   **60%** = Total body water
> *   **40%** = Intracellular fluid
> *   **20%** = Extracellular fluid

### Measurement of Body Fluid Compartments

The measurement of fluid volumes relies on the **[[Indicator dilution principle]]**. A known mass of a specific indicator substance is injected into the compartment, allowed to disperse evenly, and its final concentration is measured. 

**Formula:** 
*Volume = Indicator Mass / Concentration*

The table below lists the specific indicators utilized to measure the primary fluid compartments:

| Body Fluid Compartment | Appropriate Indicators |
| :--- | :--- |
| **Total body water (TBW)** | Deuterium oxide ($D_2O$), Tritium oxide, Aminopyrine |
| **Extracellular fluid (ECF)** | Inulin, [[Sucrose]], [[Mannitol]] |
| **Plasma volume (PV)** | Radiolabeled [[Albumin]], Evan's Blue dye |
| **Blood volume (BV)** | Chromium tagged RBCs |

#### Derived Compartment Volumes
Certain fluid compartments cannot be measured directly with an indicator and must be calculated using basic subtraction or derived equations:
1.  **Interstitial fluid** = Extracellular fluid - Plasma volume
2.  **Intracellular fluid** = Total body water - Extracellular fluid
3.  **Total blood volume** = Plasma volume / (1 - [[Dengue Syndrome|Hematocrit]])

### Ionic Composition of Body Fluids

The distribution of electrolytes varies significantly between the Intracellular fluid and the Extracellular fluid, primarily maintained by active transport mechanisms like the $Na^+$/$K^+$ ATPase pump. 

*   **Extracellular fluid (ECF):**
    *   *Dominant Cation:* [[Sodium]] ($Na^+$)
    *   *Dominant Anions:* Chloride ($Cl^-$) and [[Bicarbonate Buffer|Bicarbonate]] ($HCO_3^-$)
*   **Intracellular fluid (ICF):**
    *   *Dominant Cations:* [[Potassium]] ($K^+$) and [[Magnesium]] ($Mg^{2+}$)
    *   *Dominant Anions:* Phosphates and Protein anions

> [!warning] Diagram Alert
> Darrow Yannet diagram illustrating changes in volume and osmolarity of extracellular and intracellular fluid compartments

### Daily Water Loss

To maintain strict fluid homeostasis, the body's daily water intake must match its water output. Fluid loss is categorized into two main types:

1.  **Sensible water loss:** Measurable fluid outputs, primarily composed of urine and feces.
2.  **Insensible water loss:** Continuous, unmeasurable fluid losses that occur without active perception. This accounts for approximately **600 to 700 mL/day** and occurs via:
    *   **Skin** (evaporation and non-active sweating)
    *   **Lungs** (humidification of expired air)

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
