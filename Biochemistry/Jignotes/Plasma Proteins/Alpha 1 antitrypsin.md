---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 614
---

# Alpha 1 antitrypsin

### Overview of Alpha-1 Antitrypsin (AAT)

Alpha 1 antitrypsin (also known as alpha-1 antiproteinase) is a highly polymorphic glycoprotein and a major component of the plasma proteins. It plays a critical role in the body's defense mechanisms against tissue damage caused by endogenous enzymes. 

*   **Molecular Weight:** Approximately 45,000 to 54,000 Daltons.
*   **Structure:** Consists of a single polypeptide chain comprising 394 [[amino acids]].
*   **Isoelectric Point (pI):** 4.0.
*   **Electrophoresis:** Constitutes over 90% of the alpha-1-globulin fraction in serum protein electrophoresis.
*   **Normal Plasma Concentration:** 200 to 290 mg/dL (or 2 to 4 g/L) in adults.

### Synthesis and Function

*   **Site of Synthesis:** AAT is primarily synthesized by [[Bilirubin Metabolism|hepatocytes]] in the liver and, to a lesser extent, by [[macrophages]]. 
*   **Principal Function:** It acts as a serine protease inhibitor (often termed a [[Serpin]] or protease inhibitor).
*   **Target Enzymes:** It potently inactivates [[trypsin]], neutrophil elastase, and various other proteolytic enzymes.
*   **Tissue Protection:** Its most crucial physiological role is the inhibition of neutrophil elastaseâ€”a powerful protease released by [[Leukocyte Classification#Neutrophils|neutrophils]] into the extracellular space during immune responsesâ€”thereby preventing the destruction of elastin in the alveolar walls of the [[Anantomical development of lungs|lungs]].

> [!warning] Diagram Alert
> Pathophysiology of Alpha-1 Antitrypsin deficiency showing unopposed neutrophil elastase destroying alveolar elastin in the lungs alongside the accumulation of misfolded AAT polymers in the endoplasmic reticulum of hepatocytes

### Genetics and Phenotypes

Alpha-1 antitrypsin is a highly polymorphic protein with multiple alleles dictating its functional capability. The phenotypes are designated by the letters "Pi" (Protease inhibitor) followed by specific letters indicating the variant.

*   **PiMM:** The most common and normal phenotype, representing normal alpha-1-antitrypsin activity.
*   **Mutant Alleles:** PiS, PiZ, PiF, and Pi- (null allele).
*   **PiZZ:** The homozygous mutant phenotype associated with a severe deficiency of functional AAT in the plasma, leading to high susceptibility to devastating diseases. 
*   **PiSZ:** A heterozygous phenotype that also secretes considerably less AAT than PiMM individuals, posing moderate disease risk.

> **Mnemonic for AAT Phenotypes:** 
> **M** = **M**arvelous (Normal, healthy lungs and liver)
> **S** = **S**low (Mildly reduced AAT, moderate risk)
> **Z** = **Z**ombie (Severe deficiency, "zombie" lungs due to emphysema and failing liver)

### Alpha-1 Antitrypsin Deficiency

A genetic deficiency of alpha-1 antitrypsin has profound clinical consequences, primarily affecting the pulmonary and hepatic systems.

#### 1. Pulmonary Manifestations ([[Emphysema]])
*   **Pathogenesis:** Without sufficient AAT, neutrophil elastase activity in the lungs is unopposed. This leads to the rampant degradation of elastin in the alveolar walls.
*   **Clinical Presentation:** Patients typically develop early-onset chronic obstructive pulmonary disease (COPD) or panacinar emphysema, often occurring in individuals younger than 45 years old even without a history of smoking.
*   **The Role of Smoking:** Cigarette smoke oxidizes a critical [[methionine]] residue (Met 358) in the active site of AAT, further destroying its ability to inhibit elastase and drastically accelerating the progression of emphysema.

#### 2. Hepatic Manifestations ([[Primary Biliary Cirrhosis|Liver Cirrhosis]])
*   **Pathogenesis:** The PiZ mutation (a glutamate-to-lysine substitution) causes the newly synthesized AAT protein to misfold. 
*   **Loop-Sheet Polymerization:** The misfolded proteins aggregate via strong interactions between a specific loop of one molecule and a prominent beta-pleated sheet of another.
*   **Cellular Damage:** These insoluble polymers accumulate within the cisternae of the [[endoplasmic reticulum]] of hepatocytes, preventing their secretion into the blood. 
*   **Clinical Presentation:** The intracellular accumulation causes hepatocyte damage, presenting as neonatal hepatitis syndrome in infants, which can progressively worsen into hepatic cirrhosis and liver failure.

### Alterations in Plasma AAT Levels

As an acute phase reactant, AAT plasma levels fluctuate in response to various physiologic and pathologic states.

| Conditions Increasing AAT (Positive Acute Phase Reactant) | Conditions Decreasing AAT |
| :--- | :--- |
| Acute, subacute, and chronic [[inflammation]] | Genetic [[Alpha 1 antitrypsin\|alpha-1-antitrypsin deficiency]] |
| Trauma, [[burns]], and [[Myocardial Infarction)\|myocardial infarction]] | Protein-losing conditions like [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] |
| Malignancy and biliary obstruction | Diffuse hypoproteinemia |
| Pregnancy and use of [[oral contraceptive pills]] | Severe emphysema and juvenile liver cirrhosis |

### Laboratory Diagnosis
*   **Serum Protein Electrophoresis:** Demonstrates a diminished or completely absent alpha-1-globulin band, providing a strong preliminary diagnostic clue.
*   **Quantitative Assays:** Direct measurement of serum AAT concentration. 
*   **Genotyping/Phenotyping:** Used to confirm specific mutant alleles (e.g., PiZZ).

### Treatment and Future Directives
*   **Enzyme Replacement Therapy (ERT):** Weekly intravenous administration of purified human AAT is used to augment plasma levels and halt lung degradation in patients with established emphysema.
*   **Preventive Measures:** Absolute avoidance of smoking to prevent further oxidative inactivation of any residual AAT.
*   **Gene Therapy:** Experimental treatments utilize modified [[adenovirus]] vectors (administered via aerosol) to introduce the normal AAT gene directly into pulmonary epithelial cells.
*   **Protein Engineering:** Research is exploring engineered AAT mutants where the vulnerable methionine residue is replaced by another amino acid, rendering the synthetic AAT resistant to oxidation from smoking.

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
