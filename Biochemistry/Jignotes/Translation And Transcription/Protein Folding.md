---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 750
---
# Protein Folding

### Fundamentals of Protein Folding

Protein folding is the physical process by which a linear polypeptide chain folds into its characteristic and functional three-dimensional structure, known as the native conformation. 

*   **Thermodynamics of Folding:** Folding occurs spontaneously to achieve the lowest [[Entropy and Enthalpy#Gibbs Free Energy|Gibbs free energy]] state. The native conformation is thermodynamically the most stable. 
*   **The Hydrophobic Effect:** The primary driving force for folding in aqueous environments is the hydrophobic effect, wherein non-polar hydrophobic amino acid side chains cluster in the interior of the protein to minimize contact with water, leaving hydrophilic polar residues on the exterior.
*   **Stabilizing Forces:** The folded 3D structure is stabilized by multiple weak, non-covalent interactions:
    *   Hydrogen bonds
    *   [[Water#Hydrophobic Interactions|Hydrophobic interactions]]
    *   Electrostatic interactions (Salt bridges)
    *   van der Waals forces
*   **Levinthal’s Paradox:** This principle states that protein folding cannot be a completely random, trial-and-error process. If a protein tried every possible conformation, it would take longer than the age of the universe to fold. Instead, proteins fold rapidly in a highly ordered, stepwise, and hierarchical manner.

> [!warning] Diagram Alert
> funnel-shaped energy landscape of protein folding, transitioning from unfolded random coils at the top wide edge down to the folded native protein at the narrow bottom

---

### Auxiliary Proteins in Folding: Chaperones and Enzymes

While the primary structure (amino acid sequence) dictates the final 3D shape, many proteins require the assistance of specialized proteins called chaperones to achieve their native state efficiently and prevent aggregation. 

#### Molecular Chaperones
Chaperones bind reversibly to hydrophobic regions of nascent or partially folded polypeptides. They prevent premature folding, incorrect intermediate formation, and inappropriate aggregation. Most are classified as heat shock proteins (HSPs) because their expression increases during cellular stress.

| Chaperone Class | Key Characteristics and Examples |
| :--- | :--- |
| **Hsp70 System** | Includes Hsp70 and its co-chaperone Hsp40. They bind to nascent polypeptides as they emerge from the ribosome to prevent premature folding. |
| **Chaperonins (Hsp60)** | Form complex, ATP-dependent, barrel-like folding chambers (e.g., the GroEL-GroES complex in bacteria or Hsp60 in eukaryotes). An unfolded protein enters the chamber, which provides an isolated environment for it to fold without aggregating with other proteins. |
| **Endoplasmic Reticulum Chaperones** | Specialized chaperones assist folding of secretory and membrane proteins. Examples include BiP (immunoglobulin heavy chain-binding protein), Calnexin, Calreticulin, and GRP-94. |

#### Folding Catalysts (Enzymes)
In addition to chaperones, specific enzymes catalyze rate-limiting steps in the folding process:
1.  **Protein disulfide isomerase (PDI):** Catalyzes the breakage and reformation of disulfide bonds, allowing the protein to swap disulfide pairings until the correct, most stable arrangement is found.
2.  **Peptidyl prolyl cis-trans isomerase (PPI):** Catalyzes the interconversion of *cis* and *trans* isomers of [[proline]] peptide bonds, which is often a slow, rate-limiting step in folding.

---

### Protein Quality Control and Degradation

If a protein fails to fold correctly despite the assistance of chaperones, it is targeted for destruction to prevent the toxic accumulation of misfolded aggregates. 

#### The Ubiquitin-Proteasome Pathway
Misfolded intracellular proteins are primarily degraded in the cytosol by the ubiquitin-proteasome system.
1.  **Ubiquitination:** The defective protein is tagged with multiple molecules of [[ubiquitin]] (a small, highly conserved 76-amino-acid protein). This requires [[Adenosine Triphosphate|ATP]] and links the C-terminus of ubiquitin to the epsilon-amino group of a lysine residue on the target protein via an isopeptide bond.
2.  **Degradation:** The polyubiquitinated protein is recognized by the 26S proteasome (a large, cylindrical protease complex). The proteasome unfolds the target, cleaves it into small peptides, and recycles the ubiquitin.

*Note on Degradation Signals:* Proteins with a **PEST sequence**—regions rich in Proline (P), [[Glutamic acid|Glutamate]] (E), [[Serine]] (S), and [[Threonine]] (T)—are rapidly targeted for ubiquitin-mediated degradation. 

> **Mnemonic for PEST sequence:** 
> "**P**roteins **E**ntering **S**wift **T**rash" (Proline, Glutamate, Serine, Threonine target the protein for rapid disposal).

> [!warning] Diagram Alert
> flowchart showing a misfolded protein being tagged by ubiquitin molecules and subsequently entering the cylindrical proteasome to be degraded into short peptides

---

### Protein Misfolding Disorders (Conformational Diseases)

When quality control mechanisms fail, misfolded proteins can aggregate into insoluble extracellular or intracellular fibrils called amyloids. These aggregates are highly resistant to proteolytic degradation and are universally rich in beta-sheet structures. 

#### 1. Prion Diseases (Transmissible Spongiform Encephalopathies)
*   **Pathogenesis:** Caused by the infectious prion protein (**PrP**). The normal cellular isoform (**PrPc**) is rich in alpha-helices. Due to a mutation or infection, it undergoes a conformational change into the disease-causing isoform (**PrPsc**), which is highly enriched in beta-sheets. 
*   **Mechanism:** PrPsc acts as a template, inducing normal PrPc molecules to misfold into the pathogenic beta-sheet form in an exponential chain reaction.
*   **Examples:** [[Creutzfeldt-Jakob disease]] (CJD) and Kuru in humans, Bovine spongiform encephalopathy (Mad Cow Disease) in cattle, and Scrapie in sheep.

#### 2. Alzheimer's Disease
*   **Pathogenesis:** The most common neurodegenerative disease. It is characterized by the accumulation of two abnormal protein aggregates in the brain:
    *   **Senile plaques:** Extracellular aggregates of beta-amyloid (Aβ42) peptides. These peptides are formed by abnormal proteolytic cleavage of the larger amyloid precursor protein (APP).
    *   **Neurofibrillary tangles:** Intracellular aggregates of hyperphosphorylated Tau protein, a microtubule-associated protein.

#### 3. Other Notable Misfolding Disorders

| Disease | Defective / Aggregating Protein | Pathological Feature |
| :--- | :--- | :--- |
| **[[Parkinson's disease]]** | Alpha-synuclein | Intracellular aggregates known as Lewy bodies in the [[substantia nigra]]. |
| **[[Huntington's disease]]** | Huntingtin protein | Expansion of a polyglutamine (CAG) repeat leads to misfolding and intracellular aggregation. |
| **[[Amyotrophic lateral sclerosis]] (ALS)** | Superoxide dismutase 1 (SOD1) / TAR DNA-binding protein | Accumulation of ubiquitinated protein inclusions in motor neurons. |
| **[[Cystic fibrosis]]** | CFTR protein | Deletion of Phe508 causes the chloride channel to misfold. It is degraded by the [[proteasome]] before reaching the cell surface, leading to loss of function. |

> **Mnemonic for major misfolding diseases:**
> "**A**bnormal **P**roteins **C**an **H**arm **P**atients"
> **A**lzheimer's, **P**rion diseases, **C**ystic fibrosis, **H**untington's, **P**arkinson's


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
