---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 72
---

# Valine

### Chemical Nature & Classification
*   **Structure:** Valine is an aliphatic amino acid possessing a branched hydrocarbon side chain.
*   **Classification by Side Chain:** It belongs to the group of branched-chain amino acids (BCAAs), alongside [[Leucine]] and [[Isoleucine]]. 
*   **Polarity:** It is a **non-polar**, highly hydrophobic amino acid.
*   **Taste:** Interestingly, Valine has a sweet taste, whereas other BCAAs like Isoleucine are bitter.

### Nutritional Importance
*   Valine is an **[[Amino Acid|essential amino acid]]**. It cannot be synthesized de novo by the human body and must be strictly supplied through the diet.

### Metabolic Fate
*   **Glucogenic Property:** Valine is a **purely glucogenic amino acid**.
*   **End Product:** Upon complete catabolism, the carbon skeleton of Valine yields Succinyl-CoA, which directly enters the [[Citric Acid Cycle|TCA cycle]] for glucose synthesis (gluconeogenesis) and energy production.

### Catabolism of Valine
The degradation of branched-chain amino acids occurs primarily in extrahepatic tissues (like skeletal muscle) rather than the liver. 

| Step | Reaction | Enzyme | Cofactor(s) / Notes |
| :--- | :--- | :--- | :--- |
| **1. Transamination** | Valine $\rightarrow$ $\alpha$-Keto acid | Branched-chain aminotransferase (or Valine transaminase) | Requires Pyridoxal phosphate (PLP). Reversible step. |
| **2. Oxidative Decarboxylation** | $\alpha$-Keto acid $\rightarrow$ Acyl-CoA derivative | Branched-chain alpha-ketoacid dehydrogenase complex | Requires 5 coenzymes: Thiamine pyrophosphate (TPP), FAD, NAD+, Coenzyme A (CoA), and Lipoic acid. |
| **3. Final Conversion** | Acyl-CoA derivative $\rightarrow$ $\rightarrow$ Succinyl-CoA | Multiple specific enzymes | Proceeds via intermediate formation of [[Propionyl-CoA]] and Methylmalonyl-CoA. |

> [!warning] Diagram Alert
> Flowchart showing the catabolic pathway of Valine converting into an alpha-keto acid, then to Propionyl-CoA, Methylmalonyl-CoA, and finally Succinyl-CoA entering the TCA cycle

### Clinical Significance & Metabolic Disorders

#### 1. [[Maple Syrup Urine Disease]] (MSUD)
*   **Biochemical Defect:** Autosomal recessive deficiency of the branched-chain alpha-ketoacid dehydrogenase complex. 
*   **Pathogenesis:** Results in the defective oxidative decarboxylation of all three BCAAs (Valine, Leucine, Isoleucine). This causes a massive accumulation of these amino acids and their corresponding $\alpha$-keto acids in the blood, CSF, and urine.
*   **Clinical Features:** 
    *   Severe [[metabolic acidosis]], lethargy, feeding difficulties, and mental retardation.
    *   Urine acquires a characteristic **burnt sugar odor** or **maple syrup odor**.
*   **Diagnosis:** Positive Rothera's test, positive Dinitrophenylhydrazine test (DNPH test), and marked elevation of BCAAs in plasma/urine via tandem mass spectrometry.
*   **Treatment:** Dietary restriction of BCAAs (Valine, Leucine, Isoleucine) and supplementation with high-dose [[Vitamin B1|Thiamine]].

#### 2. Hypervalinemia
*   **Biochemical Defect:** A very rare metabolic defect caused by the specific deficiency of Valine transaminase.
*   **Pathogenesis:** Results in the inability to perform the initial transamination step of Valine degradation.
*   **Clinical Features:** Elevated levels of Valine in the blood and urine without the elevation of corresponding keto-acids. It presents with neurological disturbances and poor feeding. 

### Mnemonics for Essential Amino Acids
To remember that Valine is an essential amino acid, use the popular mnemonics:
*   **PVT TIM HALL:** 
    **P**henylalanine, **V**aline, **T**hreonine, **T**ryptophan, **I**soleucine, **M**ethionine, **H**istidine, **A**rginine, **L**eucine, **L**ysine.
*   **MeTT VIL PhLy** (Read as "Met Will Fly"):
    **M**ethionine, **T**hreonine, **T**ryptophan, **V**aline, **I**soleucine, **L**eucine, **Ph**enylalanine, **Ly**sine.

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
