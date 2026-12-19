---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 78
---
# Methionine

### Chemistry and Classification of Methionine

*   **Essentiality**: It is an [[Amino Acid|essential amino acid]] and must be supplied in the diet. 
    *   *Mnemonic for Essential Amino Acids*: **MeTT VIL PHLY** (Read as "Met will fly") — **Me**thionine, **T**hreonine, **T**ryptophan, **V**aline, **I**soleucine, **L**eucine, **Ph**enylalanine, **Ly**sine.
*   **Metabolic Fate**: It is a purely glucogenic amino acid. Its carbon skeleton yields succinyl-CoA, which enters the tricarboxylic acid cycle (TCA cycle).
*   **Structural Feature**: Contains a sulfur atom in a thioether linkage (–S–CH3). It is non-polar and hydrophobic.
*   **Translation**: Codes for the initiation codon (**AUG**); hence, it provides the first amino acid in the translation of eukaryotic proteins.

---

### Major Metabolic Functions

Methionine serves as the precursor for several biologically critical compounds and pathways:

1.  **Principal Methyl Donor**: It is activated to form [[S-adenosylmethionine]] (SAM), the most important methyl group donor in the body for [[transmethylation reactions]].
2.  **Precursor for Cysteine**: Provides the sulfur atom for the synthesis of [[cysteine]] (a non-essential amino acid) via the transsulfuration pathway. The carbon skeleton for cysteine comes from [[serine]].
3.  **Synthesis of Creatine**: Synthesized from three amino acids: methionine, [[arginine]], and [[glycine]]. 
4.  **Synthesis of Polyamines**: SAM is decarboxylated and serves as a precursor for the synthesis of the polyamines [[spermidine]] and [[spermine]] (important for cell growth and proliferation).

---

### Metabolism of Methionine

> [!warning] Diagram Alert
> Flowchart demonstrating the Methionine Cycle, the formation of SAM, transmethylation, and the branching of Homocysteine into the remethylation pathway and the transsulfuration pathway

The metabolism of methionine involves the formation of SAM, donation of the methyl group, and the subsequent fates of [[One-Carbon Metabolism|homocysteine]].

#### 1. Activation to S-Adenosylmethionine (SAM)
*   **Reaction**: Methionine + ATP → S-adenosylmethionine (SAM) + Pi + PPi
*   **Enzyme**: Methionine adenosyltransferase (MAT)
*   **Significance**: The activation makes the methyl group on the sulfur atom highly labile and ready for transfer.

#### 2. Transmethylation Reactions
*   SAM donates its methyl group to various acceptor molecules, becoming S-adenosylhomocysteine (SAH).
*   *Key Transmethylation Examples*:
    *   [[Norepinephrine]] → [[Epinephrine]]
    *   Guanidinoacetate → Creatine
    *   [[Phosphatidylethanolamine]] → [[Phosphatidylcholine]] (Lecithin)
    *   [[Serotonin]] → [[Melatonin]]

#### 3. Formation of Homocysteine
*   S-adenosylhomocysteine is hydrolyzed to form homocysteine and [[adenosine]].

#### 4. Fates of Homocysteine
Homocysteine sits at a metabolic branch point and has two major fates:

| Metabolic Fate | Pathway Details | Key Enzyme | Required Vitamin Cofactor(s) |
| :--- | :--- | :--- | :--- |
| **Remethylation** (Methionine Conservation) | Homocysteine receives a methyl group from **N5-methyl THF** to resynthesize methionine. | Methionine synthase (Homocysteine methyltransferase) | [[Vitamin B12]] (Methylcobalamin) and [[Folic Acid\|Folic acid]] (B9) |
| **Transsulfuration** (Cysteine Synthesis) | Homocysteine condenses with serine to form cystathionine, which is then cleaved into cysteine and alpha-ketobutyrate. | Cystathionine beta-synthase (CBS) and Cystathionase | [[Vitamin B6]] (Pyridoxal phosphate / PLP) for both enzymes |

*Note: The alpha-ketobutyrate formed in the transsulfuration pathway is further converted to [[propionyl-CoA]] and ultimately to succinyl-CoA (making methionine glucogenic).*

---

### Clinical Correlations and Metabolic Disorders

#### 1. Homocystinuria
A group of metabolic disorders characterized by the abnormal accumulation of homocysteine in the blood and urine.
*   **Classic Homocystinuria (Type I)**: 
    *   **Defect**: Deficiency of cystathionine beta-synthase. 
    *   **Clinical Features**: 
        *   [[Ectopia lentis]] (downward and inward dislocation of the lens)
        *   Skeletal abnormalities mimicking [[Marfan syndrome]] (e.g., arachnodactyly, pectus excavatum)
        *   Intellectual disability
        *   Increased risk of premature arterial and venous [[thrombosis]] (major cause of early death).
    *   **Treatment**: Methionine-restricted diet supplemented with cysteine. Administration of high doses of Vitamin B6 (PLP), Folic acid, and Vitamin B12. Betaine can also be given to promote an alternative remethylation pathway.
*   **Non-Classic Homocystinuria**: Due to defects in remethylation (e.g., deficiency of methylene tetrahydrofolate reductase or failure to form methylcobalamin).

#### 2. The "Folate Trap"
*   In the event of [[Vitamin B12 deficiency]], methionine synthase cannot function.
*   Folate becomes irreversibly "trapped" in the form of **N5-methyl THF**, leading to a functional [[Folic Acid|folate deficiency]]. This causes impaired purine/pyrimidine synthesis, resulting in [[megaloblastic anemia]].

#### 3. Hypermethioninemia
*   **Defect**: Deficiency of hepatic methionine adenosyltransferase (MAT I/III).
*   **Clinical Feature**: Often benign but characterized by a peculiar "boiled cabbage" body and urine odor.

#### 4. Oasthouse Syndrome (Smith-Strang Disease)
*   **Defect**: Malabsorption of methionine and other neutral amino acids from the gut and renal tubules.
*   **Clinical Feature**: Alpha-hydroxybutyrate is formed by gut bacteria and absorbed, causing the urine to smell like an Oasthouse (hops-like or dried celery).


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
