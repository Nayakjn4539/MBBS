---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 26
---

# Nucleus and Nucleolus

### Structure and Organization of the [[Nucleus]]

The nucleus is the largest and most prominent subcellular organelle in eukaryotic cells, serving as the control center of the cell and the repository for genetic information. 

*   **Occurrence**: Present in all eukaryotic cells except mature erythrocytes (RBCs) and the superficial cells of the [[epidermis]]. 
*   **Size and Proportion**: Typically 4 to 6 μm in diameter. It occupies most of the available intracellular space in highly specialized cells like small lymphocytes and spermatozoa.

> [!warning] Diagram Alert
> Structure of the eukaryotic nucleus showing the double-membrane nuclear envelope, nuclear pores, nucleoplasm, chromatin fibers, and the dense nucleolus

#### 1. Nuclear Envelope
The nucleus is completely surrounded by a double-membrane structure that separates the nuclear contents from the [[cytosol]].
*   **Outer Membrane**: Physically continuous with the membranes of the [[endoplasmic reticulum]] (ER). It is often studded with [[ribosomes]].
*   **Inner Membrane**: Supported by a structural protein meshwork known as the nuclear lamina.
*   **Perinuclear Space**: The space between the inner and outer membranes is continuous with the lumen of the rough endoplasmic reticulum (RER).

#### 2. Nuclear Pore Complex
The nuclear envelope is perforated by numerous multi-protein assemblies called nuclear pore complexes (average diameter of ~90 Å to 90 nm). 
*   **Function**: They act as selectively permeable channels for the controlled, bidirectional movement of particles and large molecules (like [[Transcription|messenger RNA]] and ribosomal subunits) between the nucleoplasm and the [[cytoplasm]].

#### 3. Nuclear Lamina
A highly organized meshwork of [[intermediate filaments]] (composed of lamins) located just underneath the inner nuclear membrane. 
*   **Function**: It supports the structural integrity and shape of the nucleus and provides attachment sites for chromatin.

#### 4. Nucleoplasm
The internal aqueous gel-like ground material (matrix) of the nucleus.
*   **Composition**: It is heavily enriched with essential enzymes required for [[DNA replication]] and RNA transcription, predominantly DNA polymerases and RNA polymerases.

#### 5. Chromatin and [[Chromosomes]]
Over 95% of the cell's deoxyribonucleic acid (DNA) is stored within the nucleus.
*   **Chromatin**: The exceptionally long DNA molecules are complexed with basic proteins called [[histones]] in a 1:1 ratio. This packaging forms structural units known as nucleosomes, which further coil into a dense mass called chromatin. 
*   **Chromosomes**: During [[mitosis]] (cell division), chromatin tightly condenses into highly organized discrete structures. Humans possess 46 chromosomes containing the entire diploid genome.

---

### Structure and Organization of the Nucleolus

The nucleolus is a highly dense, non-membranous subcompartment located within the nucleoplasm, closely associated with the inner nuclear envelope. 

*   **Prominence**: It is extremely prominent in cells that are actively engaged in protein synthesis (e.g., [[Bilirubin Metabolism|hepatocytes]], neurons).
*   **Core Function**: It is the exclusive site for ribosomal RNA (rRNA) transcription, processing, and the assembly of ribosomal subunits.
*   **Enzymatic Profile**: Contains [[Inhibitors of RNA Synthesis|RNA polymerase]], RNAase, and ATPase. Notably, it *lacks* [[DNA polymerase]].

#### Table: Comparison between Nucleus and Nucleolus

| Feature | Nucleus | Nucleolus |
| :--- | :--- | :--- |
| **Membrane** | Bound by a double-membrane (nuclear envelope) | Non-membranous, dense aggregate of macromolecules |
| **Primary Content** | [[DNA]], mRNA, [[tRNA]], nucleoplasm, chromatin | rRNA, ribosomal proteins |
| **Key Polymerase** | DNA polymerase and RNA polymerase | Exclusively RNA polymerase (specifically RNAP I) |
| **Major Function** | DNA replication, Transcription, genetic storage | Synthesis of rRNA, assembly of ribosomes |

---

### Nuclear Transport Mechanisms

Proteins required for nuclear functions (e.g., histones, [[Cellular Activation#Transcription Factors|transcription factors]], topoisomerases) are synthesized in the cytoplasm and must be actively imported into the nucleus. Similarly, RNA molecules must be exported. 

1. **Nuclear Localization Signal (NLS)**: Proteins destined for the nucleus contain a specific address tag called an NLS. This is typically a short sequence rich in basic [[amino acids]] (specifically [[Arginine]] and [[Lysine]]).
2. **Carrier Proteins**: Soluble cytosolic proteins known as importins (importin $\alpha$ and $\beta$) recognize and bind the NLS.
3. **Translocation**: The complex docks at the nuclear pore complex and is translocated inward—an energy-dependent process requiring the GTPase Ran protein.
4. **Nuclear Export Signal (NES)**: Macromolecules meant to leave the nucleus carry an NES, which binds to exportins for transport into the cytoplasm.

---

### Functions of the Nucleus and Nucleolus

*   **Storage of Genetic Material**: Acts as the repository of hereditary information ensuring genetic continuity.
*   **DNA Replication**: Duplication of the genome before [[Cell life cycle|cell division]].
*   **DNA Repair**: Utilizes specialized enzymes to correct DNA damage and maintain genomic integrity.
*   **Transcription**: Synthesis of all major forms of RNA: messenger RNA (mRNA), transfer RNA (tRNA), and ribosomal RNA (rRNA).
*   **Ribosome Biogenesis**: The nucleolus orchestrates the coupling of rRNA with ribosomal proteins (imported from the cytoplasm) to form functional ribosomal subunits, which are then exported out of the nucleus.

---

### Clinical Significance & Applied Biochemistry

#### 1. [[Nucleus and Nucleolus|Hutchinson-Gilford Progeria Syndrome]] (HGPS)
*   **Pathology**: An extremely rare, fatal genetic condition characterized by accelerated, premature aging beginning at birth. 
*   **Biochemical Defect**: Caused by a mutation resulting in the accumulation of an abnormal, truncated version of Lamina A (a structural protein of the nuclear lamina) known as progerin.
*   **Cellular Impact**: The accumulation severely distorts the nuclear envelope, compromising nuclear stability, DNA synthesis, and [[Inhibitors of RNA Synthesis\|RNA synthesis]].
*   **Clinical Presentation**: Patients exhibit stunted growth, distinct facial features, wrinkled skin, [[Alopecia Areata|alopecia]], and severe [[atherosclerosis]], usually succumbing to [[Cardiovascular Diseases|cardiovascular disease]] in their early teens. 

#### 2. Nuclear Alterations in Malignancy 
*   **[[Clinical Aspects of Neoplasia|Cancer cells]]** frequently display heavily altered nuclear morphology. Characteristically, the nuclei become hyperchromatic (darkly staining) due to abundant chromatin. 
*   The **nuclear-to-cytoplasm ratio** may drastically increase, approaching 1:1 in malignant neoplasia (compared to the normal 1:4 or 1:6 ratio). The nucleolus also frequently enlarges due to the massive demand for [[protein biosynthesis]] in rapid cellular proliferation.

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
