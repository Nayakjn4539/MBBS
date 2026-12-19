---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 71
---

# Alanine

**Alanine** is a highly abundant, simple aliphatic amino acid that plays a central role in human metabolism, particularly in the transport of nitrogen and the maintenance of blood glucose during fasting. 

#### Chemistry and Classification
*   **Nutritional Classification:** Non-essential amino acid (readily synthesized in the human body).
*   **Metabolic Classification:** Purely Glucogenic amino acid (its carbon skeleton is converted into [[Glucose]]).
*   **Chemical Classification:** Neutral amino acid, Aliphatic amino acid.
*   **Structure:** It is a monoamino monocarboxylic acid. Its variable side chain (R-group) is a simple methyl group (-CH3). 

| Feature | Characteristic |
| :--- | :--- |
| **Side Chain** | Methyl group (-CH3) |
| **Polarity** | Non-polar (Hydrophobic) |
| **Isoelectric pH (pI)** | 6.02 |
| **Metabolic Fate** | [[Pyruvate]] |
| **Primary Tissue Source** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]] |

#### Biosynthesis and Catabolism
The synthesis and degradation of Alanine are governed by a single, freely reversible [[Transamination]] reaction.
*   **Reaction:** Pyruvate + [[Glutamic acid|Glutamate]] â‡Œ Alanine + Alpha-ketoglutarate
*   **Enzyme:** [[Alanine transaminase|Alanine aminotransferase]] (ALT), formerly known as Serum glutamate-pyruvate transaminase (SGPT).
*   **Coenzyme:** Pyridoxal phosphate (PLP), the active form of [[Vitamin B6]].
*   *Anabolic phase:* When synthesized, the amino group from Glutamate is transferred to Pyruvate.
*   *Catabolic phase:* During degradation, the amino group of Alanine is removed, regenerating Pyruvate, which can enter the [[Citric Acid Cycle|TCA cycle]] or [[Gluconeogenesis]].

#### Physiological Role: The Glucose-Alanine Cycle (Cahill Cycle)
The most critical metabolic function of Alanine is its participation in the **[[Glucose-Alanine Cycle]]**, which prevents ammonia toxicity and supplies the liver with substrates for glucose production during fasting or exercise.

1.  **In Skeletal muscle:** During rigorous exercise or starvation, muscle proteins are broken down into Branched-chain amino acids (BCAAs). The toxic amino groups from these BCAAs are transferred to Alpha-ketoglutarate to form Glutamate. Glutamate then transfers the amino group to Pyruvate (derived from muscle [[Glycolysis]]) to form Alanine.
2.  **Transport:** Alanine serves as the primary non-toxic carrier of [[Ammonia]] from the skeletal muscle through the bloodstream to the Liver.
3.  **In the Liver:** Alanine is transaminated back into Pyruvate and Glutamate.
    *   The amino group from Glutamate enters the [[Urea cycle]] to be detoxified and excreted as Urea.
    *   The Pyruvate undergoes Gluconeogenesis to form new Glucose, which is transported back to the muscle to be used as energy.

> [!warning] Diagram Alert
> Glucose-Alanine Cycle (Cahill Cycle) illustrating the transport of alanine from muscle to the liver, the conversion of alanine to glucose and urea, and the return of glucose back to the muscle

#### Clinical and Diagnostic Significance

*   **Hepatocellular Damage (Liver Disease):** 
    *   The enzyme Alanine aminotransferase (ALT) is predominantly found in the cytoplasm of liver cells. 
    *   Elevated serum ALT levels are a highly specific Biomarker for liver cell injury, such as in Viral hepatitis, [[Alcoholic liver disease]], and Nonalcoholic fatty liver disease. 
    *   *Diagnostic ratio:* In most liver diseases, ALT is higher than AST (Aspartate aminotransferase). However, in alcoholic liver disease, the AST:ALT ratio is typically > 2.
*   **Prolonged Fasting and Starvation:** 
    *   During fasting, muscle proteolysis provides amino acids to the liver. Because of the Glucose-Alanine Cycle, the circulating plasma levels of Alanine rise significantly as it acts as the primary substrate for hepatic Gluconeogenesis.
*   **Urea Cycle Disorders:** 
    *   In conditions like Ornithine transcarbamoylase deficiency (OTC deficiency), the failure to detoxify ammonia leads to a backlog of nitrogen. This presents clinically with marked elevations of plasma Alanine and [[Glutamine]], alongside severe [[Hyperammonemia]].

#### Mnemonic
To remember the clinical specificity of ALT vs. AST:
*   **ALT** = **A**lanine **L**iver **T**ransaminase (**L** stands for **Liver-specific**).
*   **AST** = **A**spartate **S**ystemic **T**ransaminase (**S** stands for **Systemic**, found in the heart, muscle, and liver).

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
