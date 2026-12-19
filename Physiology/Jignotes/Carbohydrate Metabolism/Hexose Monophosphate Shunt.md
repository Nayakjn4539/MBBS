---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 712
---

# Hexose Monophosphate Shunt

### Hexose Monophosphate Shunt (HMP Shunt) / [[Energetics of HMP Shunt Pathway|Pentose Phosphate Pathway]]

*Please note: While the provided sources highlight the role of the hexose monophosphate shunt in generating [[NADPH]] via [[glucose-6-phosphate dehydrogenase]] in the [[cytoplasm]] (specifically its stimulation by [[Thyroid-Stimulating Hormone|TSH]] for the peroxidase reaction in the [[thyroid gland]]), the detailed biochemical steps, phase breakdowns, and clinical syndromes below are not from the given sources. You may want to independently verify this supplemental information.*

> [!warning] Diagram Alert
> Flowchart of the Hexose Monophosphate Shunt showing the irreversible oxidative phase generating NADPH and the reversible non-oxidative phase generating Ribose-5-phosphate

The hexose monophosphate shunt (also known as the pentose phosphate pathway or phosphogluconate pathway) is an alternative route for the metabolism of [[glucose]]. It does not generate or consume [[Adenosine Triphosphate|ATP]] but serves critical biosynthetic and protective functions. 

#### Location
*   **Intracellular:** Exclusively in the cytoplasm (e.g., hepatocyte cytoplasm).
*   **Organ distribution:** Highly active in the liver, adipose tissue, [[adrenal cortex]], thyroid gland, [[Red Cells|erythrocytes]] (RBCs), and mammary glands (during lactation). 

#### Key Phases of the Pathway

| Feature | Oxidative Phase | Non-Oxidative Phase |
| :--- | :--- | :--- |
| **Reversibility** | Irreversible | Reversible |
| **Primary Function** | Generation of NADPH | Synthesis of 5-carbon sugars (e.g., Ribose-5-phosphate) |
| **Starting Material** | Glucose-6-phosphate | Ribulose-5-phosphate |
| **Key Enzyme** | Glucose-6-phosphate dehydrogenase (G6PD) | Transketolase (requires Thiamine pyrophosphate) |
| **Output** | 2 NADPH, 1 CO2, 1 Ribulose-5-phosphate | Fructose-6-phosphate, Glyceraldehyde-3-phosphate |

#### Physiological Significance

**1. Production of NADPH**
The HMP shunt is the major source of intracellular NADPH, which is required for several essential cellular processes:
*   **Reductive Biosynthesis:** Crucial for the synthesis of [[fatty acids]], [[cholesterol]], and [[steroid hormones]].
*   **Protection against Oxidative Stress:** NADPH is required by [[glutathione reductase]] to maintain a continuous supply of reduced glutathione (GSH). This protects cells, especially erythrocytes, from reactive oxygen species and [[oxidative stress]].
*   **Thyroid Hormone Synthesis:** Thyroid-stimulating hormone (TSH) directly stimulates the entry of glucose into the hexose monophosphate shunt. This generates the NADPH necessary for the peroxidase reaction, a critical step in the iodination of tyrosine residues during thyroid hormone synthesis.
*   **Respiratory Burst:** Used by the enzyme NADPH oxidase in [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]] to generate superoxide radicals for killing phagocytosed bacteria.

**2. Production of Ribose-5-Phosphate**
*   Provides the structural pentose sugar backbone required for the de novo synthesis of nucleotides (DNA and RNA) and vital cellular coenzymes (ATP, NAD+, FAD, Coenzyme A).

#### Clinical Correlations

**[[Glucose-6-Phosphate Dehydrogenase Deficiency]] (G6PD Deficiency)**
*   **Pathophysiology:** An X-linked recessive disorder causing decreased activity of glucose-6-phosphate dehydrogenase. This defect fundamentally limits NADPH production.
*   **Consequence:** Without adequate NADPH, erythrocytes cannot maintain their reduced glutathione pools. Exposure to oxidative stress (e.g., antimalarial drugs, sulfonamides, fava beans, or severe infections) leads to the oxidation of [[hemoglobin]] and cell membrane damage. 
*   **Clinical Presentation:** Results in episodic hemolytic anemia. 
*   **Histology:** Characterized by the presence of Heinz bodies (precipitated oxidized hemoglobin) and bite cells (RBCs that have had Heinz bodies removed by splenic macrophages).

**Wernicke-Korsakoff Syndrome**
*   **Pathophysiology:** The key enzyme of the non-oxidative phase, transketolase, requires [[Vitamin B1]] (thiamine) as a mandatory cofactor. 
*   **Consequence:** In severe thiamine deficiency (commonly seen in chronic alcoholism), transketolase activity is markedly reduced, thereby impairing the non-oxidative phase of the shunt. 
*   **Diagnosis:** Measurement of erythrocyte transketolase activity before and after the addition of exogenous thiamine is used as a reliable diagnostic biochemical test for this deficiency.

#### Mnemonic
To easily recall the core purposes of the **HMP** Shunt:
**H**elps **M**ake **P**entoses (for DNA/RNA synthesis)
**H**elps **M**ake **P**rotection (NADPH for Glutathione and oxidative stress defense)
**H**elps **M**acrophages **P**hagocytose (NADPH for the respiratory burst)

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
