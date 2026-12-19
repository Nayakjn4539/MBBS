---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 85
---

# Phenylalanine

### Overview and Classification
*   **Essentiality**: Phenylalanine is an **essential amino acid**, meaning it cannot be synthesized by the human body and must be obtained adequately through the diet.
*   **Chemical Nature**: It is an **aromatic amino acid** characterized by the presence of a benzene ring in its side chain, making it highly non-polar and hydrophobic.
*   **Metabolic Fate**: It is both **glucogenic and ketogenic**. Its complete degradation ultimately yields fumarate (which can enter the gluconeogenic pathway) and acetoacetate/[[Acetyl-CoA carboxylase|acetyl-CoA]] (which enters the ketogenic pathway).

### Metabolism of Phenylalanine

#### Conversion to Tyrosine
The major metabolic fate of phenylalanine in normal individuals is its irreversible conversion to [[tyrosine]]. Because of this reaction, adequate dietary intake of tyrosine reduces or "spares" the dietary requirement for phenylalanine.

*   **Enzyme**: **[[Phenylalanine hydroxylase]]** (PAH).
*   **Nature of Reaction**: It is a mixed-function oxidase (monooxygenase) reaction that occurs primarily in the liver.
*   **Cofactors Required**: 
    *   **Tetrahydrobiopterin** ($BH_4$), which acts as an electron donor.
    *   **Molecular oxygen** ($O_2$).
    *   **[[NADPH]]**, which is required by the enzyme **dihydropteridine reductase** to reduce the oxidized biopterin ($BH_2$) back to its active tetrahydrobiopterin ($BH_4$) form.

> [!warning] Diagram Alert
> Flowchart showing the conversion of phenylalanine to tyrosine, highlighting the roles of phenylalanine hydroxylase, tetrahydrobiopterin, molecular oxygen, and the regeneration cycle involving dihydropteridine reductase and NADPH

### Clinical Significance: Phenylketonuria (PKU)
[[Phenylketonuria]] is the most common inborn error of amino acid metabolism, inherited in an autosomal recessive pattern. 

#### Types of PKU
1.  **Classical PKU (Type I)**: Caused by a genetic deficiency or absence of the enzyme **phenylalanine hydroxylase**.
2.  **Non-Classical PKU (Atypical)**: Caused by a defect in the synthesis or regeneration of the required coenzyme, **tetrahydrobiopterin** (e.g., a deficiency in dihydropteridine reductase).

#### Pathogenesis and Clinical Features
When the primary pathway to synthesize tyrosine is blocked, phenylalanine accumulates to toxic levels in the blood and tissues. It is then diverted into alternative, normally minor catabolic pathways.
*   **Formation of Phenylketones**: Phenylalanine undergoes transamination to form **phenylpyruvate**. This is further reduced to **phenyllactate** or decarboxylated to **phenylacetate**. These metabolites are excreted in the urine.
*   **Mousy/Musty Odor**: Phenylacetate conjugates with [[glutamine]] to form phenylacetylglutamine, which imparts a highly characteristic mousy or musty odor to the patient's urine and sweat.
*   **Neurological Symptoms**: Elevated blood phenylalanine levels saturate the large neutral amino acid transporters at the Blood-Brain Barrier. This competitively inhibits the cerebral uptake of other essential amino acids (like tyrosine and tryptophan), impairing neurotransmitter synthesis and brain development. Left untreated, this results in severe intellectual disability, seizures, developmental delay, and hyperactivity.
*   **Hypopigmentation**: Excess phenylalanine competitively inhibits **tyrosinase**, the key copper-containing enzyme required for melanin synthesis. Consequently, patients typically present with fair skin, blonde hair, and blue eyes.

#### Diagnosis of PKU
*   **Neonatal Screening**: Routinely performed shortly after birth using tandem mass spectrometry to detect elevated blood phenylalanine.
*   **Guthrie Test**: A classic bacterial inhibition assay utilizing *Bacillus subtilis*, which requires high levels of phenylalanine to grow, thus identifying positive samples.
*   **Ferric Chloride Test**: A traditional urine test where the addition of $FeCl_3$ to urine containing phenylpyruvate produces a characteristic **green color**.

#### Management and Treatment
*   **Dietary Restriction**: A diet strictly low in phenylalanine must be initiated within the first 7-10 days of life to prevent cognitive impairment. *Note: Phenylalanine cannot be eliminated entirely from the diet, as it remains an essential amino acid required for basic protein synthesis.*
*   **Tyrosine Supplementation**: Because the endogenous synthesis pathway is severed, **tyrosine becomes an essential amino acid** for these individuals and must be supplemented in the diet.
*   **Avoidance of Aspartame**: Patients must strictly avoid the artificial sweetener aspartame, as it is a dipeptide composed of aspartic acid and the methyl ester of phenylalanine.
*   **Alternative Therapies**: Supplementation with large neutral amino acids (LNAAs) to compete with phenylalanine at the blood-brain barrier, and administration of sapropterin (a synthetic $BH_4$ analog) for those with cofactor-responsive non-classical PKU.

### Mnemonics
*   **Essential Amino Acids**: **"PVT TIM HALL"** or **"MeTT VIL PHLY"** (Read as: Met will fly).
    *   **P**henylalanine, **V**aline, **T**hreonine, **T**ryptophan, **I**soleucine, **M**ethionine, **H**istidine, **A**rginine (semi-essential), **L**eucine, **L**ysine.
*   **Amino Acids that are both Glucogenic and Ketogenic**: **"PITT"** 
    *   **P**henylalanine, **I**soleucine, **T**yrosine, **T**ryptophan.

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
