---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 90
---

# Shock

### Definition of Shock
Shock is a clinical state of cardiovascular collapse characterized by inadequate perfusion of cells and tissues, resulting in [[Postural Hypotension|hypotension]] and cellular hypoxia. At the outset, cellular injury is reversible; however, prolonged, uncompensated shock eventually leads to irreversible tissue injury, impaired cellular metabolism, and death.

### Classification and Etiology
Shock is broadly classified into three major types based on the underlying etiology, along with a few other variants:

1. **[[Hypovolemic shock]]**: Characterized by a reduction in the circulating blood volume.
   *   *Causes:* Severe hemorrhage (trauma, surgery), or fluid loss (severe burns, crush injuries, excessive vomiting, severe diarrhea).
2. **[[Cardiogenic shock]]**: Results from direct myocardial damage or a mechanical abnormality of the heart, leading to pump failure, low cardiac output, and reduced blood pressure.
   *   *Causes:* Myocardial infarction, [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]], extrinsic compression (cardiac tamponade), or outflow obstruction ([[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]).
3. **[[Septic shock]]** (Toxaemic shock): Occurs due to widespread endothelial injury and activation, leading to peripheral vasodilation and pooling of blood.
   *   *Causes:* Severe bacterial infections (predominantly Gram-positive infections like streptococci and pneumococci, followed by Gram-negative infections like *E. coli*), fungal or rickettsial sepsis, and [[superantigens]].
4. **Other Types**:
   *   **[[Neurogenic shock]]**: Results from interruption of the sympathetic vasomotor supply (e.g., spinal cord injury).
   *   **Anaphylactic shock**: Initiated by a generalized [[type I hypersensitivity reaction]] (IgE-mediated) associated with systemic vasodilation and dramatically increased vascular permeability.

> [!warning] Diagram Alert
> Flowchart illustrating the classification and etiology of different types of shock

### Pathogenesis

#### 1. Hypovolemic Shock
Loss of blood or plasma volume $\rightarrow$ Decreased circulating blood volume $\rightarrow$ Decreased [[venous return]] to the heart $\rightarrow$ Low [[cardiac output]] $\rightarrow$ Reduced tissue perfusion $\rightarrow$ Cellular [[hypoxia]] and shock.

#### 2. Cardiogenic Shock
Intrinsic myocardial damage or mechanical obstruction $\rightarrow$ Failure of the heart to pump adequately $\rightarrow$ Decreased cardiac output $\rightarrow$ Reduced tissue perfusion $\rightarrow$ Shock. Severe left-sided heart failure also reduces the entry of blood from pulmonary veins, leading to fluid shifting into the pulmonary interstitial space and alveoli, resulting in [[Hemodynamic Pulmonary Edema|pulmonary edema]].

#### 3. Septic Shock
Systemic microbial infection triggers a dysregulated host response. Microbial products (e.g., endotoxin) cause massive activation of leukocytes and endothelial cells $\rightarrow$ Release of inflammatory cytokines (TNF, IL-1, IL-6) $\rightarrow$ Systemic vasodilation, increased vascular permeability, and endothelial injury $\rightarrow$ Widespread tissue hypoperfusion. It is highly associated with disseminated intravascular coagulation (DIC) and profound metabolic derangements.

### Stages of Shock
Deterioration of circulation in shock is a progressive and continuous phenomenon. It is arbitrarily divided into three pathophysiological stages:

1. **Non-progressive (Compensated shock)**:
   *   Reflex compensatory mechanisms are activated to maintain vital organ perfusion.
   *   *Mechanisms:* Activation of baroreceptors, release of [[catecholamines]] and [[antidiuretic hormone]] (ADH), activation of the renin-angiotensin-aldosterone axis, and generalized sympathetic stimulation.
   *   *Effects:* Tachycardia, peripheral vasoconstriction (causing characteristic cool, pale skinâ€”though early septic shock may present with warm, flushed skin), and renal fluid conservation. Blood is shunted away from the skin and non-vital organs to adequately oxygenate the brain and heart.
2. **Progressive shock (Decompensated)**:
   *   Characterized by widespread tissue hypoxia and the onset of worsening circulatory and metabolic derangements.
   *   Intracellular aerobic respiration is replaced by anaerobic glycolysis, leading to excessive production of lactic acid and [[Metabolic Acidosis|lactic acidosis]].
   *   Arteriolar dilation and blood pooling in the microcirculation further reduce cardiac output, leading to anoxic injury to endothelial cells and subsequent disseminated intravascular coagulation.
3. **Irreversible shock**:
   *   Cellular and tissue injury becomes so severe that survival is not possible, even if hemodynamic defects are corrected.
   *   Ischemic bowel may allow intestinal flora to enter the bloodstream, superimposing bacteremic shock.
   *   Complete renal shutdown occurs due to [[Acute kidney Injury|acute tubular necrosis]].

> [!warning] Diagram Alert
> Flowchart showing the pathophysiology and stages of shock from the compensated to the irreversible phase

### Morphological Changes in Organs
The cellular and tissue effects of shock are essentially those of hypoxic injury combined with microvascular thrombosis. Tissues can recover completely if the patient survives, except for neurons and cardiomyocytes.

*   **Kidneys**: A major target; develops acute tubular necrosis (acute renal failure). The kidney appears enlarged, swollen, and congested. Tubules show focal necrosis with pigmented casts (from hemoglobin or myoglobin leakage).
*   **Lungs**: Usually resistant to hypoxic injury in pure hypovolemic shock. However, in bacterial sepsis or trauma, changes of diffuse alveolar damage (DAD) occur, leading to "shock lung" or [[acute respiratory distress syndrome]] (ARDS).
*   **[[Adrenal Glands - Anatomy and Physiology|Adrenal glands]]**: Shows lipid depletion in cortical cells due to increased steroid synthesis. Focal hemorrhages may occur in the inner cortex. Massive hemorrhagic necrosis of the entire adrenal gland is seen in [[Waterhouse-Friderichsen syndrome]] (associated with severe meningococcal septicemia).
*   **Brain**: Exhibits ischemic encephalopathy. Grossly, the brain is swollen with flattened gyri and narrowed sulci; microscopically, neuronal necrosis is evident.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]]**: Patchy mucosal hemorrhages and ischemic necrosis (hemorrhagic enteropathy).
*   **[[Heart]]**: Shows focal and widespread coagulation necrosis of myocardial fibers, subendocardial hemorrhages, and contraction band necrosis.

### Complications of Shock
> **Mnemonic:** **ADAM**
> **A** - **A**RDS (Acute respiratory distress syndrome)
> **D** - **D**IC (Disseminated intravascular coagulation)
> **A** - **A**cute Renal Failure (Acute tubular necrosis)
> **M** - **M**ODS (Multiple organ dysfunction syndrome)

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
