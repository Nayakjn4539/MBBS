---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 88
---
# Histidine

### Chemistry and Classification of Histidine

Histidine is a heterocyclic, basic amino acid that plays a vital role in human metabolism, structural biology, and acid-base regulation. 

*   **Classification based on Side Chain:** Heterocyclic (contains an **imidazole ring**).
*   **Polarity:** It is a **polar amino acid** and carries a positive charge.
*   **Nutritional Requirement:** It is a **semi-essential amino acid** (synthesized partially in the body but inadequate to support rapid growth in children and pregnancy).
*   **Metabolic Fate:** It is a purely **glucogenic amino acid**, ultimately yielding **alpha-ketoglutarate**.

**Mnemonic for Basic Amino Acids:**
**HAL** = **H**istidine, **A**rginine, **L**ysine

### Buffering Action of Histidine
*   The **imidazole group** of histidine has a pKa value of 6.1.
*   Because its pKa is exceptionally close to the physiological pH (7.4), histidine is the amino acid responsible for the **maximum buffering capacity** of proteins at physiological pH.
*   In proteins like **[[hemoglobin]]** and various **[[plasma proteins]]**, the imidazolium group of histidine residues strongly contributes to buffering action. 

---

### Metabolism of Histidine

The major catabolic pathway of histidine converges into the **[[Citric Acid Cycle|TCA cycle]]** for energy or [[gluconeogenesis]]. 

> [!warning] Diagram Alert
> Flowchart of Histidine catabolism showing conversion from Histidine to Urocanic acid, to FIGLU, and finally to Glutamate and Alpha-ketoglutarate

1. **Non-oxidative Deamination:** Histidine is deaminated by the enzyme **histidase** to form **urocanic acid**.
2. **Hydration:** Urocanic acid is hydrated by *urocanase* to form *imidazolone propionic acid*.
3. **Hydrolysis:** This intermediate is hydrolyzed to yield **formiminoglutamic acid** (**FIGLU**).
4. **One-Carbon Transfer:** The formimino group of FIGLU is transferred to tetrahydrofolate (THFA) forming *N5-formimino-THFA* and **[[glutamic acid]]**.
5. **Entry to TCA Cycle:** Glutamic acid undergoes transamination or oxidative deamination to form **alpha-ketoglutarate**, classifying histidine as glucogenic.

#### Clinical Application: [[FIGLU Excretion Test]]
*   The conversion of FIGLU to glutamate strictly requires **[[Folic Acid|folic acid]]** as a coenzyme.
*   In **folic acid deficiency**, this metabolic block leads to the accumulation of FIGLU, which is subsequently excreted in urine.
*   **Histidine Load Test:** A patient is given an oral load of histidine, and a 24-hour urine collection is analyzed. High urinary FIGLU is a highly sensitive diagnostic marker for folic acid deficiency.

---

### Specialized Products Derived from Histidine

#### 1. [[Histamine]]
Histidine undergoes simple decarboxylation to form the potent biogenic amine, **histamine**. 
*   **Enzyme:** **Histidine decarboxylase**.
*   **Coenzyme:** **Pyridoxal phosphate** (PLP / Vitamin B6).

**Functions of Histamine and Receptors:**
| Receptor | Target/Effect |
| :--- | :--- |
| **H1 Receptor** | Mediates smooth muscle contraction, enhanced vascular permeability, and allergic reactions. |
| **H2 Receptor** | Stimulates **gastric acid secretion** (HCl) in the stomach. |
| **H3 Receptor** | Regulates synthesis and release of histamine within the brain. |

*Clinical Note:* Histamine mediates severe allergic reactions and anaphylaxis, leading to a fall in blood pressure due to vasodilation. 

#### 2. Biologically Important Peptides
Histidine combines with other molecules to form specialized peptides found predominantly in muscle and brain tissues:
*   **Carnosine** (Beta-alanyl histidine): Found in skeletal muscle.
*   **Anserine** (Methyl carnosine): Formed by methylation of carnosine.
*   **Homocarnosine** (GABA + histidine): Found in brain tissues.
*   **Ergothioneine**: A sulfur-containing histidine derivative acting as an antioxidant in red blood cells, liver, and brain.

---

### Metabolic Disorders of Histidine

| Metabolic Disorder | Enzyme Defect | Biochemical & Clinical Features |
| :--- | :--- | :--- |
| **[[Histidinemia]]** | **Histidase** | Autosomal recessive. Accumulation of histidine in blood/urine. Transamination pathways take over, leading to high urinary **imidazole pyruvic acid** (which can give a false-positive ferric chloride test like PKU). Clinical features: Mental retardation and delayed speech development. Managed with low histidine diet. |
| **Urocanic aciduria** | *Urocanase* | Excretion of **urocanic acid** and histidine in urine. Considered a benign condition with minimal clinical manifestations. |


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
