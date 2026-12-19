---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 628
---

# Protein Buffer

### Protein Buffer System

[[Protein|Proteins]] are among the most abundant and powerful buffer systems in the body, primarily functioning within the [[Chemical acid-base buffer systems\|intracellular fluid]] (ICF) and [[Blood\|blood plasma]]. Because [[amino acids]] (the building blocks of proteins) contain both acidic and basic groups, proteins are **amphoteric**â€”they can act as both acids and bases depending on the shifts in the physiological pH.

#### Mechanism of Action
The buffering capacity of a protein is determined by the ionizable groups of its constituent amino acids. 
*   **In an acidic environment (Low pH):** The basic amino group (-NH2) binds to excess [[Chemical acid-base buffer systems|hydrogen ions]] (H+) to form -NH3+.
*   **In a basic environment (High pH):** The acidic carboxyl group (-COOH) donates a proton (H+) to neutralize excess hydroxide ions (OH-), forming H2O.

> [!warning] Diagram Alert
> mechanism of protein buffering showing amphoteric nature of amino acids accepting and donating protons

#### The Key Role of Histidine
While terminal amino and carboxyl groups contribute to buffering, their pKa values are far from the normal [[Acid Base Equillibrium|blood pH]] of 7.4. The most crucial component for protein buffering at physiological pH is the **imidazole group** of the [[amino acid]] **[[histidine]]**.
*   The imidazole group has a pKa ranging from approximately 6.1 to 7.3 (depending on the local protein environment), which is remarkably close to the normal blood pH of 7.4.
*   This property allows histidine residues to seamlessly accept or donate hydrogen ions in the physiological range, making it the most effective buffer group among all amino acids.

*Mnemonic:* **"His Buffer is Basic"** â†’ **His**tidine acts as the best **Buffer** for maintaining the **Basic** (slightly alkaline) physiological pH of 7.4.

#### Major Types of Protein Buffers

**1. Plasma Proteins**
*   Represented mainly by [[albumin]] and globulins and denoted as the Na+ Pr- / H+ Pr- system.
*   Act as buffers in the [[extracellular fluid]] (ECF) and blood plasma.
*   Each albumin molecule contains 16 histidine residues.
*   While their overall buffering capacity is quantitatively less than that of [[hemoglobin]], they are vital for balancing the pH of the plasma.

**2. Hemoglobin (Intracellular Buffer)**
*   Hemoglobin (Hb) is the major intracellular buffer of the blood, located densely within [[Red Cells|erythrocytes]] (RBCs).
*   It is far more effective than [[plasma proteins]] due to its massive concentration and a higher number of histidine residues (each Hb molecule contains 38 histidine residues).
*   **Deoxygenated hemoglobin** (HHb) is a weaker acid and a stronger base than **oxygenated hemoglobin** (HbO2). Therefore, as Hb releases oxygen in the tissues, the unprotonated imidazole group readily binds the hydrogen ions generated from carbon dioxide (CO2) metabolism.

#### Comparison: Hemoglobin vs. Plasma Proteins

| Feature | Hemoglobin | Plasma Proteins |
| :--- | :--- | :--- |
| **Location** | Inside erythrocytes (RBCs) | In blood plasma |
| **Primary Component** | Globin chains rich in histidine (38 residues/molecule) | Albumin (16 histidine residues/molecule) |
| **Buffering Capacity** | Very High | Moderate |
| **H+ Binding per Gram** | Binds ~0.183 mEq of H+ per gram | Binds ~0.110 mEq of H+ per gram |
| **Role in CO2 Transport** | Acts via isohydric transport of CO2 | Functions mainly in standard plasma buffering |

#### Clinical Significance
*   **Hypoalbuminemia:** Conditions that cause a severe drop in plasma proteins (e.g.,[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]], [[Primary Biliary Cirrhosis|liver cirrhosis]], protein-energy malnutrition) can mildly impair the body's buffering capacity in the plasma, increasing susceptibility to acid-base shifts.
*   **Anemia:** A severe reduction in hemoglobin concentration directly reduces the [[blood]]'s primary intracellular buffering capacity, potentially making the patient more vulnerable to acid-base imbalances (e.g., rapid pH shifts during exercise or respiratory stress).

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
