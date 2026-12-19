---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 398
---

# Inherited tubular disorders

### Fanconi Syndrome

**Definition and Pathophysiology**
Fanconi syndrome is a generalized reabsorptive defect of the proximal tubule of the [[kidney]]. Because the [[proximal convoluted tubule]] is responsible for reabsorbing the bulk of filtered solutes, a defect here leads to the massive loss of essential nutrients and ions into the urine. 
*   **Failed Reabsorption:** The tubule loses its ability to reabsorb [[amino acids]], [[glucose]], [[phosphate]], [[Uric Acid Synthesis Inhibitors|uric acid]], [[sodium]], [[potassium]], bicarbonate, and low-molecular-weight proteins.
*   **Acid-Base Imbalance:** The failure to reabsorb [[sodium bicarbonate]] and decreased excretion of ammonium ($NH_4^+$) directly results in proximal renal tubular acidosis (Type II RTA).

**Etiology**
*   **Inherited:** Can be passed down as an autosomal trait or X-linked trait.
*   **Acquired:** Arises secondary to other conditions such as [[multiple myeloma]], [[amyloidosis]], heavy metal toxicity, or exposure to certain chemotherapeutic drugs. Tubular injury often targets these cells because they secrete and reabsorb many drugs and toxins.

**Clinical Features**
*   **Urinary Findings:** Aminoaciduria, glucosuria (despite having a normal plasma glucose level), and [[proteinuria]].
*   **Blood Findings:** [[Hypophosphatemia]], hypouricemia, and [[hypokalemia]].
*   **Systemic Complications:** 
    *   [[Rickets]] (in children) and [[osteomalacia]] (in adults) secondary to severe hypophosphatemia.
    *   [[Metabolic acidosis]].
    *   Salt wasting, polyuria, and occasionally [[nephrogenic diabetes insipidus]].

> **Mnemonic for Fanconi Syndrome:**
> **FANCONI** 
> **F**ails **A**t **N**ormal **C**onservation **O**f **N**utrients & **I**ons. (Everything spills into the urine!)

> [!warning] Diagram Alert
> Diagram showing a cross-section of the proximal convoluted tubule with crossed-out transport arrows for glucose, amino acids, bicarbonate, and phosphate, leading to their accumulation in the tubular lumen

---

### Bartter Syndrome

**Definition and Pathophysiology**
Bartter syndrome is a rare autosomal recessive disorder characterized by a transport defect in the thick ascending limb of the [[loop of Henle]]. 
*   **Mutations:** It is most commonly caused by mutations in the Na+-K+-2Cl- symporter (SLC12A1), but can also result from defects in the apical K+ channel (ROMK) or the basolateral Cl- channel.
*   Because the thick ascending limb is responsible for reabsorbing about 25% of filtered sodium, a defect here causes massive salt wasting and prevents the kidney from concentrating urine properly.

**Clinical Features**
*   **Electrolyte & Acid-Base:** Presents with profound hypokalemia and [[metabolic alkalosis]].
*   **Fluid Status:** Patients exhibit polyuria and salt wasting. This continuous fluid loss leads to volume depletion.
*   **Hormonal Response:** The chronic volume depletion stimulates renin secretion, resulting in [[secondary hyperaldosteronism]] and juxtaglomerular hyperplasia. Notably, this occurs *without* [[edema]].

**Treatment**
*   Aggressive replacement of sodium chloride and potassium losses.
*   Administration of NSAIDs (to block prostaglandin synthesis).
*   Use of aldosterone antagonists such as spironolactone.

> **Mnemonic for Bartter Syndrome:**
> **BARTTER** sounds like **BARTER**. You *trade away* all your sodium and potassium in the loop of Henle, making you lose volume!

---

### [[Regulation of ECF volume#Liddle Syndrome|Liddle Syndrome]]

**Definition and Pathophysiology**
Liddle syndrome is a rare autosomal dominant disorder that affects the distal tubule and [[collecting duct]]. 
*   **Mutation:** Caused by activating mutations in the $\beta$ or $\gamma$ subunits of the amiloride-sensitive epithelial sodium channel (ENaC).
*   **Channel Hyperactivity:** The mutation prevents normal degradation of the channels, resulting in continuous, unregulated sodium reabsorption and coupled potassium excretion.

**Clinical Features**
*   **Blood Pressure:** Inappropriate and excessive retention of sodium and water leads to severe extracellular fluid volume expansion and aggressive [[Systemic hypertension|hypertension]].
*   **Electrolytes:** Severe hypokalemia and metabolic alkalosis.
*   **Hormonal Profile:** The clinical picture strongly mimics [[primary hyperaldosteronism]] (Conn's syndrome). However, due to the massive volume expansion, the body suppresses renin secretion, which in turn leads to *low* [[aldosterone]] levels.

**Treatment**
*   Treated effectively with the potassium-sparing diuretic amiloride, which directly blocks the hyperactive ENaC activity.

> **Mnemonic for Liddle Syndrome:**
> **LIDDLE** makes your blood pressure **NOT little**! (Features severe hypertension due to hyperactive ENaC).

> [!warning] Diagram Alert
> Flowchart comparing the pathogenesis of Bartter syndrome (loss of function in the loop of Henle) versus Liddle syndrome (gain of function in the collecting duct) leading to their respective blood pressure phenotypes

---

### Summary Comparison of Inherited Tubular Disorders

| Feature | Fanconi Syndrome | Bartter Syndrome | Liddle Syndrome |
| :--- | :--- | :--- | :--- |
| **Defect Location** | Proximal convoluted tubule | Thick ascending limb | Distal tubule / Collecting duct |
| **Genetic Inheritance** | Autosomal or X-linked (also acquired) | [[Autosomal recessive]] | [[Autosomal dominant]] |
| **Primary Defect** | Generalized reabsorption failure | Defect in Na+-K+-2Cl- symporter or related channels | Hyperactive epithelial sodium channel (ENaC) |
| **Blood Pressure** | Normal or low (due to polyuria) | Normal or low (volume depletion) | High (Severe hypertension) |
| **Key Blood Findings** | Hypophosphatemia, hypokalemia, metabolic acidosis | Hypokalemia, metabolic alkalosis | Hypokalemia, metabolic alkalosis |
| **Aldosterone / Renin** | Normal | High (Secondary hyperaldosteronism) | Low (Suppressed by volume expansion) |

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
