---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 491
---
# Glutathione

### Chemistry and Structure of Glutathione

Glutathione (GSH) is a biologically critical tripeptide primarily synthesized in the [[cytosol]] of mammalian cells. 

*   **Amino Acid Composition**: It is composed of three amino acids: [[Glutamic acid]], [[Cysteine]], and [[Glycine]].
*   **Chemical Name**: Gamma-glutamyl-cysteinyl-glycine.
*   **Atypical Linkage**: It features an unusual, atypical peptide bond between the gamma-carboxyl group of Glutamate and the alpha-amino group of Cysteine. This protects it from degradation by standard intracellular proteases.
*   **Active Site**: The functional "business" end of the molecule is the free sulfhydryl group (-SH) of Cysteine, which is why it is commonly abbreviated as **GSH** (reduced form) or **GSSG** (oxidized disulfide form).

*Mnemonic to remember the amino acids in Glutathione:*
**"G-C-G"** stands for **G**lutamate, **C**ysteine, **G**lycine.
*(Think: **G**lutathione **C**ontains **G**lycine)*

> [!warning] Diagram Alert
> Chemical structure of Glutathione showing the atypical gamma-glutamyl linkage and the free sulfhydryl group on the cysteine residue

### Biosynthesis of Glutathione

The synthesis of Glutathione is a non-ribosomal, ATP-dependent process that takes place entirely in the cytosol.

1.  **Step 1**: Glutamic acid + Cysteine + [[Adenosine Triphosphate|ATP]] $\rightarrow$ Gamma-glutamylcysteine + ADP + Pi (Enzyme: Gamma-glutamylcysteine synthetase)
2.  **Step 2**: Gamma-glutamylcysteine + Glycine + ATP $\rightarrow$ Glutathione + ADP + Pi (Enzyme: Glutathione synthetase)

### Biochemical Functions of Glutathione

Glutathione has a diverse array of biochemical roles, which can be summarized in the following table:

| Function Category | Detailed Role & Mechanism | Key Enzymes / Structures |
| :--- | :--- | :--- |
| **Antioxidant & Free Radical Scavenging** | Scavenges [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] and lipid peroxides, neutralizing them to water. This is vital for maintaining RBC membrane integrity and preventing hemolysis. | Glutathione peroxidase (Requires [[Selenium]]) |
| **Amino Acid Transport** | Transports neutral amino acids across cell membranes in the intestine, kidney tubules, and brain. | [[Gamma-glutamyl transferase]] (Part of the [[Meister Cycle\|Meister's cycle]]) |
| **Detoxification (Phase II)** | Conjugates with endogenous and exogenous toxins (xenobiotics), rendering them highly water-soluble for urinary excretion as mercapturic acids. | Glutathione-S-transferase (GST) |
| **Reduction of Methemoglobin** | Reduces non-functional [[Methemoglobinemia\|Methemoglobin]] (Fe3+) back to functional oxygen-carrying [[Hemoglobin]] (Fe2+). | Non-enzymatic reduction directly by GSH |
| **Enzyme Protection** | Protects crucial sulfhydryl enzymes (e.g., Glyceraldehyde-3-phosphate dehydrogenase) from oxidative inactivation. | Direct interaction with -SH groups |
| **Melanin Synthesis** | Converts Dopa-quinone into Glutathione-Dopa, a precursor for pheomelanin (red/yellow pigment). | Non-enzymatic coupling |

### Detailed Functional Pathways

#### 1. Amino Acid Transport: Meister's Cycle (Gamma-Glutamyl Cycle)
*   **Mechanism**: Functions actively in the [[kidney]], intestine, and brain to absorb neutral amino acids. 
*   Glutathione reacts with the target amino acid via the membrane-bound enzyme Gamma-glutamyl transferase (GGT). The amino acid is transported into the cell attached to the gamma-glutamyl radical.
*   **Energetics**: The cycle releases the amino acid intracellularly and regenerates Glutathione, consuming **3 ATP molecules** per cycle.

> [!warning] Diagram Alert
> Flowchart of the Meister's Gamma-Glutamyl Cycle demonstrating amino acid transport across the cell membrane and subsequent ATP consumption

#### 2. Detoxification and Conjugation
*   Glutathione plays a major role in **Phase II Xenobiotic metabolism**.
*   The enzyme Glutathione-S-transferase (GST) attaches GSH to various toxic substrates, including:
    *   [[Organophosphorus compounds]]
    *   Halogenated compounds
    *   Heavy metals (e.g., lead, mercury)
    *   Drug metabolites (e.g., toxic intermediates of [[Paracetamol]])

#### 3. Coenzyme Functions
Glutathione acts as a requisite coenzyme or cofactor for several critical enzymes:
*   **Glyoxylase**: Converts methylglyoxal to [[Lactic Acid Formation|lactic acid]].
*   **Maleyl-acetoacetate isomerase**: Involved in Tyrosine metabolism (cis-trans isomerization).
*   **Formaldehyde dehydrogenase**: Oxidizes formaldehyde to formic acid.
*   **Cyclo-oxygenase (PG-Synthetase)**: Involved in the synthesis of [[prostaglandins]] from [[arachidonic acid]].

### Regeneration of Reduced Glutathione
Continuous neutralization of free radicals oxidizes two GSH molecules into one disulfide-linked **GSSG** (Oxidized Glutathione). 
*   **Regeneration Reaction**: GSSG + NADPH + H+ $\rightarrow$ 2 GSH + NADP+
*   **Enzyme**: [[Glutathione reductase]] (Contains FAD as a prosthetic group).
*   **Source of NADPH**: The required [[NADPH]] is strictly supplied by the [[Hexose Monophosphate Shunt]] (HMP Shunt) via the enzyme [[Glucose-6-phosphate dehydrogenase]] (G6PD).

### Clinical Correlations & Applied Biochemistry

#### Glucose-6-Phosphate Dehydrogenase (G6PD) Deficiency
*   **Pathogenesis**: A defect in G6PD results in deficient NADPH production. Without NADPH, Glutathione reductase cannot regenerate GSH.
*   **Consequence**: Reactive oxygen species accumulate, causing oxidative damage to the RBC membrane and the precipitation of denatured hemoglobin as Heinz bodies. 
*   **Clinical Presentation**: Patients present with episodic hemolytic anemia triggered by oxidative stress (e.g., antimalarial drugs like primaquine, sulfa drugs, fava beans).

#### Acetaminophen (Paracetamol) Toxicity
*   **Pathogenesis**: Overdoses of [[Acetaminophen]] generate a toxic metabolite known as NAPQI (N-acetyl-p-benzoquinone imine), which rapidly depletes hepatic stores of Glutathione.
*   **Consequence**: Depletion of GSH leads to unmitigated oxidative stress and severe centrilobular hepatic necrosis.
*   **Antidote**: N-acetylcysteine (NAC) is administered because it directly replenishes Cysteine, the rate-limiting amino acid necessary for the de novo synthesis of Glutathione.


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
