---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 42
---

# Composition of Body Fluids

### Total Body Water (TBW)
Water is the single largest constituent of the human body. The [[Total body water]] relative to total body weight undergoes significant changes from fetal life through adulthood:
*   **Early fetal life**: TBW comprises **~90%** of body weight.
*   **At birth (Term neonates)**: TBW reduces to **75–80%**.
*   **By 1 year of age to puberty**: TBW progressively declines to **60%** and stabilizes.
*   **Variation based on body composition**: Since adipose tissue has a considerably lower water content than lean muscle, adolescent females and overweight/obese children inherently have a lower TBW percentage compared to their leaner or male counterparts.

### Fluid Compartments
The Total body water is primarily distributed into two major physiological compartments separated by a [[cell membrane]]:

**1. Intracellular Fluid (ICF)**
*   Constitutes **two-thirds (2/3)** of the TBW.
*   It is the fluid contained within the body's cells.

**2. Extracellular Fluid (ECF)**
*   Constitutes **one-third (1/3)** of the TBW.
*   The ECF is further subdivided into two sub-compartments in a **3:1 ratio**:
    *   **[[Extracellular fluid|Interstitial fluid]] (Extravascular space)**: Makes up **3/4th** of the ECF. It exists as a collagen/gel matrix providing structural rigidity, serving as an important reservoir of fluid, especially within the skin and connective tissue.
    *   **Plasma water (Intravascular space)**: Makes up **1/4th** of the ECF. Preservation of the intravascular volume is of paramount importance for hemodynamic stability and homeostasis. 

> [!warning] Diagram Alert
> Pie chart illustrating the distribution of Total Body Water into Intracellular Fluid (2/3) and Extracellular Fluid (1/3), with a further breakdown of ECF into Interstitial Fluid (3/4) and Blood Plasma (1/4)

### Electrolyte Composition of Body Compartments
Different fluid compartments possess vastly different electrolyte profiles. The balance and appropriate distribution of fluids between these spaces is maintained by a complex interplay of colloid oncotic pressure (primarily determined by proteins), membrane permeability, and hydrostatic pressure.

| Compartment | Major Cations (Positive Ions) | Major Anions (Negative Ions) |
| :--- | :--- | :--- |
| **Extracellular fluid (ECF)** | [[Sodium]] ($Na^+$) | Chloride ($Cl^-$), [[Bicarbonate Buffer\|Bicarbonate]] ($HCO_3^-$) |
| **Intracellular fluid (ICF)** | [[Potassium]] ($K^+$) | Organic phosphates ($PO_4^{3-}$), Intracellular proteins |

> *Mnemonic for major ions:* **"Salt is Outside, K is in the Cell"**
> Think of a salty ocean (ECF) bathing the cells, so **Na+** and **Cl-** are high outside. **K+** (Potassium) is kept high inside the cell. 

### Osmolality and Tonicity
*   **Osmolality**: The total solute concentration of a fluid, expressed as mOsm/kg. Normal plasma osmolality is strictly maintained between **285 to 295 mOsm/kg**. 
    *   *Calculation:* `Plasma osmolality = 2 × Na (mEq/L) + [BUN (mg/dL) / 2.8] + [Glucose (mg/dL) / 18]`.
    *   The difference between measured and calculated osmolality is known as the **osmolal gap**.
*   **Tonicity (Effective Osmolality)**: Relates specifically to solutes that *cannot* freely cross the cell membrane (e.g., sodium), thereby exerting an osmotic force that moves water. Solutes like urea contribute to osmolality but easily cross cell membranes, thus having no effect on tonicity.

### Water Balance and Regulation
The maintenance of a normal plasma osmolality and optimal fluid levels represents a delicate balance between fluid intake and fluid losses. 

**Inputs (Water Gain)**
*   **Oral Fluids** (~60%)
*   **Food** (~30%)
*   **Water of oxidation** (~10%) (Generated endogenously from cellular metabolism).

**Outputs (Water Loss)**
*   **Urine output** (~60%): The major obligatory loss, proportional to the solute load requiring excretion. 
*   **Insensible water loss** (~28%): Continuous evaporation from the moist surfaces of the skin and the respiratory tract. Plays a pivotal role in thermoregulation.
*   **Stool** (~8%).
*   **[[Sweat]]** (~4%): Considered a 'sensible loss', sweat is hypotonic ($Na^+$ concentration 35 to 65 mEq/L) and serves to cool the body. Extreme heat can exponentially increase fluid and electrolyte losses through sweating.

**Regulatory Mechanisms**
Fluctuations in body fluid osmolality are detected by **[[osmoreceptors]]** in the Adrenal Gland. 
*   **Hyperosmolality** triggers intense thirst and the release of **[[Antidiuretic hormone]]** (ADH/vasopressin) from the posterior pituitary gland, promoting free water reabsorption in the distal tubules and collecting ducts of the kidneys.
*   **Hypovolemia** activates the **[[Renin-angiotensin-aldosterone system]]** and prompts the release of ADH to retain sodium and water, thus restoring the effective circulating volume.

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
