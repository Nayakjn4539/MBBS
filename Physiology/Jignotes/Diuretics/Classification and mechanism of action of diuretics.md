---
status: pending
tags: []
subject: Physiology
topic: Diuretics
up: 384
---

# Classification and Mechanism of Action of Diuretics

Diuretics are pharmacological agents used clinically to increase the rate of urine volume output, primarily to reduce [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] in conditions associated with [[edema]] and [[Systemic hypertension\|hypertension]]. They achieve this by inhibiting the reabsorption of [[sodium]] and water at various specific sites along the renal tubule.

> [!warning] Diagram Alert
> schematic representation of a nephron showing the specific tubular sites of action for the different classes of diuretics

### 1. Osmotic Diuretics
*   **Examples:** [[Mannitol]], Urea, [[Sucrose]].
*   **Site of Action:** Primarily the proximal tubule and [[loop of Henle]].
*   **Mechanism of Action:** 
    *   These are osmotically active molecules that are freely filtered by the glomerular capillaries but are poorly reabsorbed by the renal tubules.
    *   Their presence significantly increases the [[osmotic pressure]] of the tubular fluid.
    *   This elevated osmotic pressure directly limits and reduces water reabsorption, flushing large amounts of tubular fluid into the urine (a process known as [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]]).

### 2. Carbonic Anhydrase Inhibitors
*   **Examples:** [[Acetazolamide]], Sulfonamide derivatives.
*   **Site of Action:** Proximal tubule.
*   **Mechanism of Action:** 
    *   They inhibit the enzyme carbonic anhydrase located in the epithelial cells of the renal tubule.
    *   This inhibition prevents the normal reabsorption of bicarbonate and sodium, leading to increased excretion of these ions along with water.

### 3. Loop Diuretics
*   **Examples:** [[Furosemide]].
*   **Site of Action:** Thick ascending limb of the loop of Henle.
*   **Mechanism of Action:**
    *   Loop diuretics potently inhibit the Na+/K+/2Cl- symporter (SLC12A1) located on the apical membrane of the thick ascending limb.
    *   By blocking this transporter, they completely halt the reabsorption of sodium, [[potassium]], and chloride in this segment, leading to profound diuresis. 

### 4. Thiazide Diuretics
*   **Examples:** Chlorothiazide.
*   **Site of Action:** [[Distal convoluted tubule]].
*   **Mechanism of Action:**
    *   Thiazides inhibit sodium chloride reabsorption in the distal tubule by blocking the Na+/Cl- cotransporter.
    *   This causes an increase in sodium excretion and water excretion. 
    *   *Note:* They also notably cause the loss of potassium in the urine, making [[hypokalemia]] a common side effect.

### 5. Potassium-Sparing Diuretics
*   **Examples:** Amiloride (ENaC blocker), Spironolactone (Aldosterone antagonist).
*   **Site of Action:** Late distal tubule and [[collecting duct]].
*   **Mechanism of Action:**
    *   **Aldosterone antagonists** (e.g., Spironolactone): Competitively block the binding of [[aldosterone]] to its receptors, preventing the aldosterone-induced synthesis of sodium channels and Na+/K+ ATPase pumps.
    *   **Epithelial sodium channel blockers** (e.g., Amiloride): Directly block the epithelial sodium channels (ENaC) on the apical membrane of principal cells.
    *   Both mechanisms prevent sodium reabsorption while concurrently reducing the secretion (and thus sparing the loss) of potassium.

### 6. Miscellaneous Diuretic Agents
*   **[[Vasopressin antagonists]] (Vaptans):** Act by competitively inhibiting the action of [[antidiuretic hormone]] (ADH) on its receptors in the kidney tubules, selectively increasing water excretion without affecting sodium.
*   **Acidifying Salts:** Examples include calcium chloride and ammonium chloride. They produce diuresis by increasing the tubular acid load, leading to an anion being excreted with sodium when the kidney's ability to replace Na+ with H+ is exceeded.
*   **[[Effects of Alcohol|Ethanol]]:** Produces temporary [[Water diuresis and osmotic diuresis#Water Diuresis|water diuresis]] by centrally inhibiting ADH secretion from the posterior pituitary.

---

### Summary Table of Common Diuretics

| Diuretic Class | Common Examples | Primary Site of Action | Primary Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **[[Osmotic Diuretics]]** | Mannitol, Urea | Proximal tubule, Loop of Henle | Increases tubular osmotic pressure, retaining water in the lumen |
| **[[Carbonic Anhydrase Inhibitors]]** | Acetazolamide | Proximal tubule | Inhibits carbonic anhydrase, reducing bicarbonate reabsorption |
| **[[Loop Diuretics]]** | Furosemide | Thick ascending limb of Loop of Henle | Inhibits Na+/K+/2Cl- symporter |
| **[[Thiazide Diuretics]]** | Chlorothiazide | Distal convoluted tubule | Inhibits Na+/Cl- cotransporter |
| **[[Potassium-Sparing Diuretics]]** | Amiloride, Spironolactone | Late distal tubule, Collecting duct | Blocks epithelial sodium channels or antagonizes aldosterone |

---

### Memory Aid (Mnemonic)
To remember the major classes of diuretics in the order of their site of action along the [[nephron]] (from proximal to distal):
**"O**ur **C**ommon **L**ittle **T**ubules **P**our"
*   **O**smotic diuretics (Proximal tubule / descending limb)
*   **C**arbonic anhydrase inhibitors (Proximal tubule)
*   **L**oop diuretics (Thick ascending limb)
*   **T**hiazides (Distal convoluted tubule)
*   **P**otassium-sparing diuretics (Collecting duct)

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
