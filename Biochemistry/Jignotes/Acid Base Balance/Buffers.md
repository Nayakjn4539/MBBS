---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 625
---
# Buffers

### Buffers in Acid-Base Balance

A buffer is a solution consisting of a weak acid and its corresponding salt (conjugate base) or a weak base and its salt. It functions as the body's **first line of defense** against acid load, acting as a temporary "shock absorbent" to resist drastic changes in hydrogen ion concentration when small amounts of acid or base are added. 

The relationship between pH, pKa, and buffer concentration is defined by the Henderson-Hasselbalch equation:
**pH = pKa + log [Salt] / [Acid]**

#### Mechanism of Buffering Action
*   **When a strong acid (H+) is added:** The added H+ ions combine with the anion (salt component) to form a weakly dissociable acid.
    *   *Example:* HCl + NaHCO3 → NaCl + H2CO3 (weak acid)
*   **When a strong base (OH-) is added:** The added OH- ions combine with the H+ derived from the weak acid component to form water.
    *   *Example:* NaOH + H2CO3 → NaHCO3 + H2O 

> [!warning] Diagram Alert
> Flowchart demonstrating the chemical mechanism of buffering when strong acids or strong bases are added to a weak acid/salt mixture

---

### Distribution of Body Buffers

Buffer systems are distributed across different [[Composition of Body Fluids#Fluid Compartments|fluid compartments]] to maintain a narrow physiological [[Acid Base Equillibrium|blood pH]] range of 7.35–7.45.

| Fluid Compartment | Primary Buffer Systems |
| :--- | :--- |
| **[[Extracellular Fluid]] (ECF) / [[Plasma]]** | 1. Bicarbonate buffer system (Most predominant)<br>2. [[Protein Buffer#Protein Buffer System\|Protein buffer system]] (Mainly [[Albumin]])<br>3. [[Phosphate Buffer\|Phosphate buffer system]] (Minor in ECF) |
| **Intracellular Fluid (ICF)** | 1. Phosphate buffer system (Major)<br>2. Protein buffer system |
| **[[Red Cells\|Erythrocytes]] (RBCs)** | 1. Hemoglobin buffer system<br>2. Bicarbonate buffer system<br>3. Phosphate buffer system |

> **Mnemonic for primary buffer locations:**
> **B**lood uses **B**icarbonate
> **I**nside Cells uses **P**hosphate (**I**ntracellular = **P**hosphate)
> **R**ed Blood Cells use **H**emoglobin (**R**BC = **H**b)

---

### Major Physiological Buffer Systems

#### 1. Bicarbonate Buffer System (NaHCO3 / H2CO3)
This is quantitatively the most significant buffer system in the extracellular fluid, accounting for 65% of buffering capacity in plasma and 40% in the whole body.
*   **Components:** [[Sodium bicarbonate]] (salt) and Carbonic acid (weak acid).
*   **Normal Ratio:** At a normal blood pH of 7.4 and a pKa of 6.1, the ratio of bicarbonate to carbonic acid is **20:1**. 
*   **Alkali Reserve:** The high concentration of bicarbonate acts as a massive alkali reserve to effectively buffer the continuous generation of metabolic acids (e.g., [[Lactic Acid Formation|lactic acid]], [[ketone bodies]]).
*   **Physiological Control:** It is highly efficient because its components are continuously regulated by two major systems:
    *   **Lungs (Respiratory mechanism):** Regulate the acid component (H2CO3) by exhaling carbon dioxide.
    *   **Kidneys (Renal mechanism):** Regulate the base component (HCO3-) by reabsorbing or excreting it.

#### 2. Phosphate Buffer System (Na2HPO4 / NaH2PO4)
This system is primarily an intracellular buffer and also plays a crucial role in renal tubular fluid.
*   **Components:** Basic phosphate (Na2HPO4) and acid phosphate (NaH2PO4).
*   **Normal Ratio:** At pH 7.4, the ratio of basic to acid phosphate is **4:1**.
*   **Optimal pKa:** Its pKa is 6.8, which is very close to physiological pH, making it a highly effective chemical buffer.
*   **Role in Kidneys:** It is essential for the excretion of titratable acidity in urine. When a strong acid enters, alkaline phosphate fixes the acid and converts it into acid phosphate, which is then excreted by the kidneys to acidify the urine.

#### 3. Protein Buffer System
Proteins are abundant in both the intracellular fluid and plasma. 
*   **Mechanism:** Proteins are amphoteric and exist as a [[zwitterion]] at their isoelectric pH. They possess dissociable acidic (-COOH) and basic (-NH2) groups.
    *   In an acidic medium: The basic amino group takes up excess H+ to form -NH3+.
    *   In a basic medium: The acidic carboxyl group donates H+ to neutralize OH- to form water.
*   **Key Amino Acid:** The imidazole group of [[histidine]] residues is the most important buffer group of proteins in the physiological pH range (its pKa is approximately 7.3). Albumin is the most important protein buffer in the plasma (contains 16 histidine residues).

#### 4. Hemoglobin Buffer System (KHb / HHb and KHbO2 / HHbO2)
[[Hemoglobin]] is the major buffer inside erythrocytes.
*   **Histidine Content:** Hemoglobin is extremely rich in histidine (38 molecules per Hb), making its imidazole group a dominant buffering agent.
*   **Oxygenation State dictates Buffering Capacity:**
    *   Oxygenated hemoglobin (HbO2) is a stronger acid and tends to release protons.
    *   Deoxygenated hemoglobin (Hb) is a weaker acid (more basic) and readily accepts protons.
*   **Isohydric Transport of CO2:** At the tissue level, CO2 diffuses into the RBC and is converted to H2CO3 by carbonic anhydrase. H2CO3 dissociates into H+ and HCO3-. The newly deoxygenated Hb perfectly buffers these free H+ ions, preventing a drop in RBC pH. In the lungs, oxygenation of Hb forces it to release these H+ ions, which recombine with HCO3- to form CO2, which is then exhaled.

> [!warning] Diagram Alert
> Action of the Hemoglobin buffer system showing the Bohr effect, Isohydric transport of CO2, and the Chloride shift within an erythrocyte at the tissue capillary level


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
