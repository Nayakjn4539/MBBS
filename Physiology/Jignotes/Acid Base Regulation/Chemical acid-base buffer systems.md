---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 371
---

### Chemical Acid-Base Buffer Systems

A **chemical acid-base buffer system** is a mixture of a weak acid and the salt of its conjugate base (or a weak base and its conjugate acid). These systems act within a fraction of a second to bind or release free **[[Chemical acid-base buffer systems\|hydrogen ions]]** (**H+**) in a solution. This prevents excessive fluctuations in **[[Acid Base Equillibrium|blood pH]]** and is considered the **First Line of Defense** in maintaining acid-base homeostasis. 

#### Basic Principles of Buffering

1. **Henderson-Hasselbalch Equation**: The efficiency and behavior of a **buffer system** can be calculated using the formula: 
   *pH = pK + log [Base] / [Acid]*
   * *Note*: The **pK** is the negative logarithm of the **ionization constant** of the acid. 
2. **Maximum Buffering Capacity**: A buffer is most effective at resisting changes in pH when the concentration of the acid and its conjugate base are equal (i.e., **pH = pK**). An effective buffer typically operates within Â±1 pH unit of its pK.
3. **Isohydric Principle**: All buffer pairs in a homogenous solution (like **[[Blood|blood plasma]]** or **interstitial fluid**) are in equilibrium with the same **H+ concentration**. Therefore, assessing a single buffer system (usually bicarbonate) provides a complete picture of all biological buffers in that compartment.

> [!warning] Diagram Alert
> Titration curve for a standard buffer system demonstrating the plateau of maximum buffering capacity where pH equals pK

---

### Major Buffer Systems in the Body

The body utilizes four primary chemical buffer systems distributed across different fluid compartments:

#### 1. [[Bicarbonate Buffer|Bicarbonate Buffer System]]
This is the most important buffer system in the **[[extracellular fluid]]** (**ECF**). 
* **Components**: Consists of a weak acid, **carbonic acid** ($H_2CO_3$), and a bicarbonate salt, such as **[[sodium bicarbonate]]** ($NaHCO_3$). 
* **Reaction**: $CO_2 + H_2O \leftrightarrow H_2CO_3 \leftrightarrow H^+ + HCO_3^-$
* **Physiological Significance**: 
  * The pK of this system is **6.1**, which is far from the normal **physiological pH** of 7.4. 
  * However, it is a highly effective **open buffer system** because its two components are independently and strictly regulated by two separate organ systems:
    * **Lungs** (Respiratory system) regulate $CO_2$.
    * **Kidneys** (Renal system) regulate $HCO_3^-$.

#### 2. Protein Buffer System
Proteins are the most plentiful and powerful buffers in the **[[Chemical acid-base buffer systems|intracellular fluid]]** (**ICF**) and **blood plasma** due to their high concentration.
* **Components**: Proteins contain free acidic carboxyl groups ($-COOH \leftrightarrow -COO^- + H^+$) and basic amino groups ($-NH_3^+ \leftrightarrow -NH_2 + H^+$) that can donate or accept protons.
* **[[Hemoglobin]]** ($Hb$): The most important protein buffer found inside **red blood cells** (**[[Red Cells|erythrocytes]]**). 
  * Buffering is primarily provided by the **imidazole groups** of the **histidine residues** on the hemoglobin molecule.
  * Deoxygenated hemoglobin is a better buffer for $H^+$ than oxygenated hemoglobin, which facilitates the transport of $CO_2$ from tissues to the lungs (**[[Haldane effect]]**).

#### 3. [[Phosphate Buffer|Phosphate Buffer System]]
This system plays a major role as an **intracellular buffer** and a **urinary buffer**.
* **Components**: Consists of **dihydrogen phosphate** ($H_2PO_4^-$, the weak acid) and **monohydrogen phosphate** ($HPO_4^{2-}$, the conjugate base).
* **Reaction**: $H_2PO_4^- \leftrightarrow H^+ + HPO_4^{2-}$
* **Physiological Significance**: 
  * Its pK is **6.8**, which is very close to the normal **intracellular pH** and the pH of **renal tubular fluid**.
  * It is highly concentrated inside cells, making it a supreme intracellular buffer.
  * In the **kidney tubules**, it buffers secreted $H^+$ to form **titratable acid**, preventing the urine from becoming too acidic (which would halt $H^+$ secretion).

#### 4. Ammonia Buffer System
This is a critical **urinary buffer** system synthesized by the **renal tubules** (specifically proximal tubules, thick ascending limb, and collecting ducts).
* **Components**: Consists of **[[ammonia]]** ($NH_3$, the base) and the **ammonium ion** ($NH_4^+$, the weak acid).
* **Reaction**: $NH_3 + H^+ \leftrightarrow NH_4^+$
* **Physiological Significance**: 
  * **Glutamine metabolism** in the kidneys generates $NH_3$ and $HCO_3^-$. 
  * $NH_3$ diffuses into the tubular lumen, binds with secreted $H^+$ to form $NH_4^+$. 
  * Because $NH_4^+$ is electrically charged, it becomes "trapped" in the lumen and is excreted. This process also generates *new* bicarbonate molecules for the blood.
  * During **chronic metabolic acidosis**, the kidneys dramatically upregulate this system to excrete massive amounts of acid.

---

### Summary of Buffer Systems

| Buffer System | Major Location | pK | Primary Function / Characteristic |
| :--- | :--- | :--- | :--- |
| **Bicarbonate Buffer System** | **Extracellular fluid** (ECF) | 6.1 | Most important ECF buffer; components are independently regulated by lungs and kidneys. |
| **Protein Buffer System** | **Intracellular fluid** (ICF), Plasma | Variable | Most abundant buffer overall; relies heavily on **hemoglobin** in red blood cells. |
| **Phosphate Buffer System** | **Intracellular fluid** (ICF), Urine | 6.8 | Powerful intracellular buffer; key for excreting **titratable acids** in urine. |
| **Ammonia Buffer System** | Urine (**Renal tubular fluid**) | 9.0 | Primary mechanism for eliminating high daily acid loads via the kidneys; traps $H^+$ in urine. |

---

### Mnemonic for Acid-Base Buffer Systems

**"Biologists Prefer Perfect Acidity"**
* **Bi**ologists = **B**icarbonate (Main ECF buffer)
* **Pr**efer = **P**roteins (Main ICF and plasma buffer, including hemoglobin)
* **Per**fect = **P**hosphate (Main intracellular & titratable urine buffer)
* **A**cidity = **A**mmonia (Main inducible urine buffer for acid excretion)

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
