---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 81
---
# Aspartic acid

### **Aspartic Acid (Aspartate)**

Aspartic acid (also referred to as Aspartate at physiological pH) is a polar, negatively charged, monoamino dicarboxylic acid. It plays a central role in human metabolism, serving as a critical intermediate in both nitrogen disposal and energy transfer mechanisms.

#### **Basic Properties and Classification**
At a physiological pH of 7.4, the $\alpha$-carboxyl and $\beta$-carboxyl side chains are deprotonated, giving the molecule a net negative charge, making it highly hydrophilic. 

> [!warning] Diagram Alert
> Chemical structure of Aspartic Acid showing the alpha-amino group, alpha-carboxyl group, and the acidic beta-carboxyl side chain at physiological pH

| **Parameter** | **Classification / Detail** |
| :--- | :--- |
| **Symbols** | Asp, D |
| **Side Chain Type** | Acidic, Charged, Polar, Hydrophilic |
| **Nutritional Class** | Nonessential amino acid (Synthesized by the body) |
| **Metabolic Fate** | Glucogenic amino acid (Forms glucose via oxaloacetate) |
| **Isoelectric Point (pI)** | Acidic pI (Calculated from the average of the two carboxyl group pKa values) |

---

#### **Biosynthesis and Degradation**
Aspartate is heavily involved in [[Transamination]] reactions. It acts as a bridge between protein metabolism and the [[Citric Acid Cycle|TCA cycle]].

*   **Synthesis**: It is synthesized primarily from [[Oxaloacetate]] (a TCA cycle intermediate) by accepting an amino group from [[Glutamic acid\|Glutamate]]. This reversible reaction is catalyzed by [[Aspartate transaminase]] (AST), which requires Pyridoxal phosphate (PLP) as a coenzyme.
*   **Degradation**: It is catabolized back to Oxaloacetate via the same reversible transamination reaction. The resulting oxaloacetate can enter the TCA cycle for energy production or the [[Gluconeogenesis]] pathway to form glucose.

---

#### **Major Metabolic Roles**

**1. Role in the Urea Cycle**
*   Aspartate provides the *second nitrogen atom* required for the synthesis of urea. 
*   It condenses with Citrulline in the cytosol to form Argininosuccinate, a reaction driven by ATP and catalyzed by Argininosuccinate synthetase. 
*   *Mnemonic for Nitrogen sources in Urea*: **A**mmonia gives the first, **A**spartate gives the second.

**2. Nucleotide Biosynthesis**
Aspartate is a fundamental building block for both purine and pyrimidine rings:
*   **Purine synthesis**: Aspartate contributes Nitrogen-1 (N1) of the purine ring and provides the amino group at the 6th position of Adenine.
*   **Pyrimidine synthesis**: Aspartate contributes the majority of the pyrimidine ring structure—specifically Nitrogen-3 (N3), Carbon-4 (C4), Carbon-5 (C5), and Carbon-6 (C6)—by combining with Carbamoyl phosphate.

**3. Malate-Aspartate Shuttle**
*   Since the inner mitochondrial membrane is impermeable to cytosolic [[NADH]] (generated during [[Glycolysis]]), the Malate-aspartate shuttle is utilized.
*   In this shuttle, Aspartate crosses from the mitochondria to the cytosol, indirectly allowing the transfer of reducing equivalents (electrons) to the [[Electron transport chain]], maximizing ATP yield.

**4. Synthesis of Asparagine**
*   Aspartate serves as the direct precursor for another amino acid, [[Asparagine]]. 
*   The enzyme Asparagine synthetase transfers an amide nitrogen from [[Glutamine]] to the $\beta$-carboxyl group of aspartate in an ATP-dependent reaction.

> [!warning] Diagram Alert
> Flowchart showing the central role of Aspartate feeding into the Urea Cycle, Purine/Pyrimidine synthesis, and the Malate-Aspartate Shuttle

---

#### **Clinical Significance**

*   **Aspartate Transaminase (AST/SGOT) as a Biomarker**:
    *   AST is widely distributed in the liver, heart, and skeletal muscle. 
    *   Elevated serum AST levels are a key diagnostic marker for Hepatocellular damage (e.g., Viral hepatitis, [[Chronic Liver Disease|Cirrhosis]], [[Alcoholic liver disease]]) and tissue necrosis (e.g., Myocardial infarction).
*   **Canavan Disease**:
    *   A severe genetic Leukodystrophy caused by a deficiency of the enzyme Aspartoacylase.
    *   This enzyme normally cleaves N-acetylaspartic acid (a derivative of aspartic acid abundant in the brain) into acetate and aspartate.
    *   *Clinical Presentation*: Toxic accumulation of N-acetylaspartic acid leads to Macrocephaly, developmental delay, persistent head lag, and progressive demyelination.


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
