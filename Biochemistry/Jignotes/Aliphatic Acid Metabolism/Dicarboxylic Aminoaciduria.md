---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 500
---
# Dicarboxylic Aminoaciduria

Dicarboxylic aminoaciduria is a rare, autosomal recessive inborn error of metabolism and membrane transport. It specifically affects the renal and intestinal transport of the acidic (dicarboxylic) amino acids, namely Aspartate and [[Glutamic acid|Glutamate]]. 

#### Pathophysiology and Genetics
*   **Transporter Defect**: The condition is caused by a mutation in the **SLC1A1 gene**, which encodes an excitatory amino acid carrier (EAAC1/EAAT3) primarily responsible for the transport of acidic amino acids.
*   **Mechanism**: Normally, this carrier protein mediates the reabsorption of dicarboxylic amino acids in the renal tubules and their absorption in the intestinal mucosa. A defect in this carrier leads to a failure in reabsorption, causing these specific amino acids to be spilled into the urine.
*   **Metabolic Consequence**: Massive urinary excretion of the dicarboxylic amino acids Glutamate and Aspartate.

#### Clinical Features
While aminoacidurias can sometimes be benign, mutations affecting the SLC1A1 gene and the resulting dicarboxylic aminoaciduria have been strongly associated with a specific and severe neurological syndrome. 

*   **Neurologic and Systemic Symptoms**: The condition is classically linked to **POLIP syndrome**.
    *   **P**olyneuropathy (damage to peripheral nerves)
    *   **O**phthalmoplegia (paralysis or weakness of eye muscles)
    *   **L**eukoencephalopathy (white matter disease of the brain)
    *   **I**ntestinal **P**seudo-obstruction (impairment of intestinal motility)

*Mnemonic for Dicarboxylic Aminoaciduria findings:*
> **"AGe Slips and causes POLIPs"**
> **A**spartate & **G**lutamate are lost.
> **S**LC1A1 is the gene.
> **POLIP** syndrome is the clinical presentation.

#### Laboratory Diagnosis
*   **Urine Amino Acid Profiling**: Demonstrates markedly elevated levels of Aspartate and Glutamate without a corresponding increase in other amino acids.
*   **Blood Amino Acid Profiling**: Plasma levels of these amino acids are typically normal or slightly decreased, confirming a renal transport defect rather than an overflow aminoaciduria.

> [!warning] Diagram Alert
> A pathophysiological flowchart showing the SLC1A1 mutation leading to defective renal tubular reabsorption, resulting in elevated urinary Aspartate and Glutamate, and branching into the systemic neurologic manifestations of POLIP syndrome

---

### Conceptual Distinction: Dicarboxylic Aminoaciduria vs. Dicarboxylic Aciduria
*Crucial distinction for Aliphatic Acid Metabolism and Exam Scenarios*

In the context of aliphatic acid metabolism, students frequently confuse **Dicarboxylic aminoaciduria** (an amino acid transport defect) with **Dicarboxylic aciduria** (a lipid metabolism/fatty acid oxidation defect). Medical literature and standard textbooks heavily emphasize differentiating the two.

#### Dicarboxylic Aciduria (Fatty Acid Oxidation Defect)
*   **Enzyme Defect**: Caused by a deficiency in **Medium-chain acyl-CoA dehydrogenase (MCAD)**.
*   **Pathophysiology**: Impaired mitochondrial [[beta-oxidation]] of medium-chain fatty acids forces the body to utilize alternative pathways, particularly omega-oxidation in the endoplasmic reticulum. This alternative pathway produces dicarboxylic acids.
*   **Metabolites Excreted**: Excretion of **C6–C10 omega-dicarboxylic acids** (e.g., adipic, suberic, and sebacic acids) rather than amino acids.
*   **Clinical Hallmark**: Presents with profound **nonketotic hypoglycemia**, lethargy, vomiting, and can lead to coma or Sudden Infant Death Syndrome (SIDS) during periods of fasting.

#### Comparison Table: The "Dicarboxylic" Excretion Disorders

| Feature | Dicarboxylic Aminoaciduria | Dicarboxylic Aciduria |
| :--- | :--- | :--- |
| **Defective Component** | Excitatory amino acid carrier (SLC1A1 gene) | Medium-chain acyl-CoA dehydrogenase (MCAD) |
| **Category of Disorder** | Amino acid transport defect | Aliphatic acid metabolism / Fatty acid oxidation defect |
| **Substances Excreted** | Acidic amino acids (Aspartate, Glutamate) | C6-C10 omega-dicarboxylic acids (fatty acid derivatives) |
| **Primary Symptoms** | Neurologic symptoms (POLIP syndrome) | Nonketotic hypoglycemia, lethargy during fasting |
| **Pathological Mechanism** | Failure of renal tubular reabsorption | Failure of beta-oxidation shifting to omega-oxidation |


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
