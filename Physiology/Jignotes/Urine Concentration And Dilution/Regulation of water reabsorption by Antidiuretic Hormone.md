---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 353
---
# Regulation of water reabsorption by Antidiuretic Hormone

### Synthesis and Storage of [[Antidiuretic Hormone]] (ADH)
Antidiuretic Hormone (also known as Vasopressin) is a peptide hormone synthesized primarily in the supraoptic nucleus (SON) and the paraventricular nucleus (PVN) of the [[Adrenal Gland\|hypothalamus]]. Once synthesized, it is packaged into vesicles and transported down the [[hypothalamo-hypophyseal tract]] bound to a carrier protein called neurophysin. These vesicles are stored in the posterior pituitary gland and released into the systemic circulation upon receiving appropriate neural signals.

### Mechanism of Action on Water Reabsorption
The primary renal action of Antidiuretic Hormone is to increase the water permeability of the late distal tubule and the [[collecting duct]]. The cellular mechanism involves the following steps:
1. **Receptor Binding:** ADH binds to the V2 receptor (a [[G Proteins|G-protein coupled receptor]]) located on the basolateral membrane of the [[principal cells]] lining the collecting ducts.
2. **Second Messenger Activation:** The receptor activation stimulates a stimulatory G-protein (Gs), which in turn activates the enzyme adenylate cyclase.
3. **Protein Kinase Cascade:** Adenylate cyclase catalyzes the conversion of ATP to [[cyclic AMP]] (cAMP). The rising intracellular [[Adenylyl Cyclase-cAMP System\|cAMP]] activates [[Protein Kinase|Protein Kinase A]] (PKA).
4. **Vesicle Insertion:** Activated PKA phosphorylates intracellular proteins, triggering the movement of cytoplasmic vesicles containing Aquaporin-2 (AQP-2) water channels to the apical membrane (luminal side) of the cell. 
5. **Water Transport:** The fusion of these vesicles inserts Aquaporin-2 into the apical membrane, making it highly permeable to water. Water passively flows from the hypotonic tubular fluid into the cell by osmosis.
6. **Exit to Bloodstream:** Water exits the cell into the hypertonic [[medullary interstitium]] and peritubular capillaries via Aquaporin-3 (AQP-3) and Aquaporin-4 (AQP-4), which are constitutively present on the basolateral membrane and are not regulated by ADH.

*Note: ADH also increases the expression of AQP-2 genes, ensuring long-term water reabsorptive capacity.*

> [!warning] Diagram Alert
> mechanism of antidiuretic hormone action on the principal cell showing v2 receptor camp pathway and aquaporin 2 insertion

### Role in Urine Concentration and Dilution
The [[kidney]] adjusts urine volume and osmolarity based on the body's hydration status, dictated entirely by the presence or absence of ADH.

*   **In the presence of High ADH (Antidiuresis/Dehydration):** Water is heavily reabsorbed from the collecting ducts into the hypertonic medullary interstitium. This leads to the excretion of a very small volume of highly concentrated urine (urine osmolarity can reach up to 1200–1400 mOsm/L, with a volume of around 0.5 L/day). ADH also upregulates urea transporters (UT-A1 and UT-A3) in the inner medullary collecting duct, enhancing urea recycling and maximizing the concentration gradient of the renal medulla.
*   **In the absence of ADH (Water Diuresis/Overhydration):** The principal cells remain largely impermeable to water because Aquaporin-2 channels are retrieved back into the cytoplasm. Without water reabsorption in the distal segments, a large volume of dilute urine is excreted (urine osmolarity drops to 30–50 mOsm/L, with volumes up to 20 L/day).

### Regulation of ADH Secretion
The release of ADH is highly sensitive to changes in plasma osmolality and [[Blood Volume Measurement|blood volume]]. 

**Mnemonic for ADH Release Triggers:** **"ADH"** stands for **A**lways **D**etects **H**ypovolemia and **H**yperosmolarity.

| Factor | Effect on ADH Secretion | Primary Sensors Involved |
| :--- | :--- | :--- |
| **Increased Plasma Osmolality** (Hypertonicity) | Strongly Stimulates | [[Osmoreceptors]] in the hypothalamus (shrinking of cells triggers firing) |
| **Decreased ECF Volume / Hypovolemia** | Stimulates | Volume receptors in the atria and great veins |
| **Decreased [[Blood Pressure]]** | Stimulates | Baroreceptors in the aortic arch and carotid sinus |
| **[[Angiotensin\|Angiotensin II]]** | Stimulates | Receptors in the central nervous system |
| **Stress, Nausea, Vomiting, Pain** | Stimulates | Central nervous system pathways |
| **Decreased Plasma Osmolality** | Inhibits | Hypothalamic osmoreceptors (swelling of cells decreases firing) |
| **Increased Blood Volume / Hypervolemia** | Inhibits | [[Atrial Natriuretic Peptide]] (ANP) and volume receptors |
| **Alcohol and Cold Temperature** | Inhibits | Central nervous system depression of ADH release |

### Applied Physiology: Disorders of ADH
An imbalance in ADH secretion or receptor responsiveness leads to severe abnormalities in water homeostasis and plasma sodium concentration.

#### 1. [[Diabetes Insipidus]] (DI)
Characterized by polyuria (excessive urination), polydipsia (excessive thirst), and the inability to concentrate urine. 
*   **Central Diabetes Insipidus:** Caused by the failure of the hypothalamus or posterior pituitary to synthesize or secrete ADH. Common causes include trauma, pituitary tumors (e.g., craniopharyngioma), or infections. *Treatment:* Exogenous ADH analog ([[Desmopressin]]).
*   **[[Nephrogenic Diabetes Insipidus]]:** Caused by the inability of the kidney to respond to normal or elevated levels of circulating ADH. It is commonly due to genetic mutations in the V2 receptor or the Aquaporin-2 gene, or acquired through drug toxicity (e.g., lithium). 

#### 2. Syndrome of Inappropriate ADH Secretion (SIADH)
Characterized by an excessive, unregulated release of ADH despite low plasma osmolality and normal or high blood volume.
*   **Mechanism:** Unrelenting ADH action leads to massive water reabsorption from the collecting duct.
*   **Clinical Features:** Patients present with water intoxication, severe dilutional hyponatremia, and cerebral edema, while paradoxically excreting concentrated urine.
*   **Causes:** Often seen as a paraneoplastic syndrome (e.g., ectopic ADH secretion from lung cancer), severe stress, or cerebral diseases.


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
