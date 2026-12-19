---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 359
---
# Regulation of Tonicity

### Regulation of Tonicity: Urine Concentration and Dilution

The regulation of [[extracellular fluid]] (ECF) tonicity (osmolality) is fundamentally dependent on the balance between water intake and water excretion. The kidneys maintain this delicate balance by excreting either a hyperosmotic (concentrated) or hypoosmotic (dilute) urine, primarily governed by the action of [[antidiuretic hormone]] (ADH, also known as arginine vasopressin or AVP) and the thirst mechanism.

---

### Core Components of Tonicity Regulation

1. **[[Osmoreceptors]]**: Specialized cells in the Adrenal Gland (specifically the organum vasculosum of the lamina terminalis and subfornical organ) detect minute changes in plasma osmolality.
2. **Antidiuretic Hormone (ADH/AVP)**: Secreted by the posterior pituitary gland in response to hyperosmolality or severe hypovolemia.
3. **Thirst Mechanism**: Hyperosmolality stimulates the conscious desire to drink water, correcting the water deficit.

> [!warning] Diagram Alert
> Feedback loop showing increased plasma osmolality stimulating the hypothalamus to increase ADH secretion and thirst, leading to renal water retention and water intake

---

### Tubular Handling of Water and Solutes (Segment by Segment)

The ability of the kidney to excrete urine with an osmolality ranging from 50 mOsm/kg to 1200-1400 mOsm/kg relies on the differential permeability of renal tubular segments to water and solutes.

#### 1. Proximal Tubule
* **Function**: Reabsorbs ~65% of filtered electrolytes and water.
* **Permeability**: Highly permeable to water via constitutively active aquaporin-1 channels.
* **Tonicity**: Water and solutes are reabsorbed in equal proportions. The tubular fluid remains **isosmotic** (~300 mOsm/L).

#### 2. [[Loop of Henle]] (The Countercurrent Multiplier)
* **Descending Thin Limb**:
  * Highly permeable to water.
  * Impermeable to solutes (NaCl).
  * Water leaves the tubule via osmosis into the hyperosmotic [[medullary interstitium]].
  * **Tonicity**: Fluid becomes increasingly **hyperosmotic** (up to 1200 mOsm/L at the hairpin turn).
* **Ascending Thin Limb**:
  * Impermeable to water.
  * Permeable to NaCl (passive diffusion out of the tubule).
* **Thick Ascending Limb**:
  * **Impermeable to water**.
  * Actively reabsorbs NaCl via the Na+-K+-2Cl- symporter (NKCC2).
  * Also known as the **diluting segment**.
  * **Tonicity**: Fluid becomes **hypoosmotic** (~100 mOsm/L) as it enters the distal tubule.

#### 3. Distal Tubule and [[Collecting Duct]]
* **Early Distal Tubule**: Continues to actively reabsorb NaCl (via Na+/Cl- symporter) and is impermeable to water. Further dilutes the fluid.
* **Late Distal Tubule & Collecting Duct**:
  * Water permeability is *strictly dependent* on antidiuretic hormone.
  * **With ADH**: ADH binds to V2 receptors on the basolateral membrane of [[principal cells]], stimulating the cAMP/PKA pathway. This triggers the exocytotic insertion of aquaporin-2 channels into the apical membrane. Water is heavily reabsorbed. Urine becomes **hyperosmotic** (concentrated up to 1200 mOsm/L).
  * **Without ADH**: Aquaporin-2 channels are removed via endocytosis. The segment remains impermeable to water. Solute reabsorption continues, leading to the excretion of large volumes of **hypoosmotic** urine (dilute, down to 50 mOsm/L).

---

### Mechanisms Establishing the Hyperosmotic Medullary Interstitium

To concentrate urine, the kidney must pull water out of the collecting duct against a concentration gradient. This requires a highly concentrated medullary interstitium, created by three main factors:

1. **Countercurrent Multiplier**: 
   * The active pumping of NaCl out of the thick ascending limb into the interstitium without accompanying water continuously adds solute to the medulla.
2. **Urea Recycling**: 
   * Urea contributes to about 50% of the inner medullary hyperosmolality. 
   * In the presence of ADH, the inner medullary collecting duct becomes highly permeable to urea via urea transporters (UT-A1). Urea diffuses into the interstitium, increasing its osmolarity, and is recycled back into the loop of Henle.
3. **[[Vasa Recta]] (Countercurrent Exchanger)**:
   * Sluggish, U-shaped capillary networks that supply blood to the medulla.
   * They act as passive exchangers, preventing the washout of the medullary concentration gradient while supplying oxygen and nutrients.

> [!warning] Diagram Alert
> The countercurrent mechanism depicting the loop of Henle acting as a multiplier, the vasa recta acting as an exchanger, and urea recycling from the collecting duct

---

### Summary Table of Tubular Permeability

| Nephron Segment | Active NaCl Transport | Water Permeability | Urea Permeability |
| :--- | :--- | :--- | :--- |
| **Proximal tubule** | High | High (Constitutive) | Moderate |
| **Descending thin limb** | None | High | Moderate |
| **Ascending thin limb** | None | Impermeable | Moderate |
| **Thick ascending limb** | High (NKCC2) | Impermeable | Impermeable |
| **Early distal tubule** | High | Impermeable | Impermeable |
| **Collecting duct (Cortical)** | High | +ADH Dependent | Impermeable |
| **Collecting duct (Medullary)**| Low | +ADH Dependent | +ADH Dependent |

> **Mnemonic for the Loop of Henle:**
> * **D**escending limb = **D**rinks water (Water leaves/permeable)
> * **A**scending limb = **A**lways absorbs solutes (Na/K/Cl leaves, water stays)

---

### Applied Physiology: Disorders of Urine Concentration

#### 1. [[Diabetes Insipidus]] (DI)
Characterized by the inability to concentrate urine, resulting in massive polyuria (large volumes of dilute urine) and severe polydipsia (excessive thirst).
* **Central Diabetes Insipidus**: Failure of the posterior pituitary to synthesize or secrete ADH (causes include head trauma, tumors, infections). *Treatment: Exogenous ADH analog (Desmopressin/DDAVP).*
* **[[Nephrogenic Diabetes Insipidus]]**: Failure of the kidneys to respond to circulating ADH (mutations in V2 receptors or aquaporin-2 channels, or drug-induced like Lithium). 

#### 2. Syndrome of Inappropriate Antidiuretic Hormone (SIADH)
* **Pathophysiology**: Inappropriately high secretion of ADH relative to serum osmolality. Causes extreme water retention.
* **Manifestations**: Results in dilutional [[hyponatremia]] and highly concentrated urine, despite low plasma osmolality. 
* **Causes**: Paraneoplastic syndromes (e.g., small cell lung carcinoma), CNS disorders, and certain pulmonary diseases.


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
