---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 296
---

# Thirst

### Thirst in the Regulation of Body Fluids

Thirst is defined as the conscious desire for water. It is a fundamental appetitive mechanism under hypothalamic control that works in concert with [[Antidiuretic Hormone\|vasopressin]] ([[antidiuretic hormone]] or ADH) to regulate [[Normal maintenance fluid and electrolyte requirements\|extracellular fluid volume]] and plasma osmolarity.

#### Neural Centers for Thirst
The [[thirst center]] is a complex of neural structures primarily located within the Adrenal Gland:
*   **Location:** The main areas are situated along the anteroventral wall of the third ventricle (which also promotes ADH release) and an anterolateral area in the preoptic nucleus. 
*   **Circumventricular Organs:** Critical structures involved include the subfornical organ (SFO) and the organum vasculosum of the lamina terminalis (OVLT). Because these structures lack a typical Blood-Brain Barrier, they are highly permeable and function as chemoreceptor zones to detect peptides and changes in circulating blood elements directly.

> [!warning] Diagram Alert
> flowchart showing the stimuli (hyperosmolarity, hypovolemia, Angiotensin II) and neural pathways integrating in the hypothalamic thirst center

#### Stimuli and Mechanisms of Thirst Activation

**1. Increased Plasma Osmolarity (Hyperosmolarity)**
*   An increase in the effective [[osmotic pressure]] of plasma (even without a change in volume) causes intracellular dehydration.
*   This is sensed by [[osmoreceptors]] located in the anterior hypothalamus (specifically near the OVLT).
*   The osmotic threshold for thirst is similar to, or slightly greater than, the threshold for increased vasopressin secretion. 

**2. Decreased Extracellular Fluid (ECF) Volume and Blood Pressure**
*   Hypovolemia (e.g., from hemorrhage) stimulates thirst independent of plasma osmolality.
*   This is mediated by neural input from cardiopulmonary baroreceptors (low-pressure sensors in the atria) and systemic arterial baroreceptors (high-pressure sensors in the aortic arch and carotid sinus).
*   Afferent signals travel via the vagus nerve and [[glossopharyngeal nerve]] to the nucleus tractus solitarius in the medulla, eventually relaying to the hypothalamus.

**3. Increased Angiotensin II**
*   Decreased [[Blood Volume Measurement\|blood volume]] and [[blood pressure]] activate the renin-angiotensin system, increasing circulating [[Angiotensin|Angiotensin II]].
*   Angiotensin II acts directly on the subfornical organ (SFO) and OVLT to strongly stimulate the neural areas concerned with thirst, serving as an important compensatory response to restore blood volume.

**4. Dryness of Mouth and Mucous Membranes**
*   Local dryness prompts a sensation of thirst. Moisture in the mouth can temporarily alleviate the sensation of thirst even before the absorbed water alters plasma osmolarity.

> **Mnemonic for Thirst Triggers:**
> **"Thirsty for a BADO drink"**
> **B** - **B**lood pressure/volume decreased (Hypovolemia)
> **A** - **A**ngiotensin II increased
> **D** - **D**ry mouth
> **O** - **O**smolarity increased 

#### Factors Regulating Thirst

| Factor | Effect on Thirst |
| :--- | :--- |
| **Increased Plasma Osmolarity** | Stimulates |
| **Decreased Blood Volume** | Stimulates |
| **Decreased Blood Pressure** | Stimulates |
| **Increased Angiotensin II** | Stimulates |
| **Dry Mouth** | Stimulates |
| **Decreased Plasma Osmolarity** | Decreases |
| **Increased Blood Volume** | Decreases |
| **Increased Blood Pressure** | Decreases |
| **Decreased Angiotensin II** | Decreases |
| **Gastric Distention** | Decreases |

*Note: Gastric distention provides rapid, short-term negative feedback to inhibit thirst immediately after drinking, preventing dangerous overhydration before the water has time to be absorbed by the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].*

#### Clinical Disorders of Thirst and Water Intake

**1. Polydipsia (Excessive Thirst)**
*   **Compensatory Polydipsia:** A normal physiological response to chronic fluid loss, commonly seen in [[diabetes mellitus]] (due to [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]] from [[glycosuria]]) and [[diabetes insipidus]] (due to lack of or resistance to ADH).
*   **Psychogenic Polydipsia:** Excessive water intake in the absence of a physiological stimulus. Often associated with mental illnesses such as [[schizophrenia]] or obsessive-compulsive disorders. This can lead to severe water intoxication and [[hyponatremia]].

**2. Adipsia (Absence of Thirst)**
*   A rare condition where a patient feels no thirst even in the presence of severe [[hypernatremia]] or volume depletion.
*   Usually results from lesions to the hypothalamic thirst centers caused by head trauma, central nervous system infection, or surgery.

**3. Hypodipsia (Inadequate Thirst)**
*   A partial deficiency in the thirst mechanism leading to inadequate water intake.
*   Frequently observed in patients who have suffered a [[Stroke and Rheumatic Heart Disease\|stroke]], elderly patients with [[Vascular Dementia|dementia]], or critically ill patients, placing them at high risk for dehydration and hypernatremia.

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
