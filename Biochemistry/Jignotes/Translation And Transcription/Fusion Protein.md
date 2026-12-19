---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 755
---

# Fusion Protein

### FUSION PROTEINS

A fusion protein (also known as a chimeric protein) is a single, continuous polypeptide created by the translation of a fusion gene. These proteins do not exist naturally in the organism's original genome but are either formed pathologically via genetic mutations or engineered intentionally through [[recombinant DNA technology]] for therapeutic, diagnostic, or research purposes.

#### Mechanism of Formation
The core principle of creating a fusion gene relies on manipulating the reading frame during transcription and translation:
*   **Removal of Termination Signals:** The stop codon from the DNA sequence coding for the first polypeptide is deleted.
*   **Sequence Appending:** The DNA sequence coding for the second protein is appended directly in-frame to the first sequence.
*   **Continuous Translation:** When the modified [[Transcription|messenger RNA]] (mRNA) is translated by the ribosome, it reads through the junction without stopping, yielding a single fusion protein containing domains from both original proteins.

> [!warning] Diagram Alert
> Flowchart illustrating the removal of a stop codon from Gene A, appending of Gene B in-frame, and the subsequent transcription and translation into a single chimeric Fusion Protein

#### Natural Occurrence and Pathology
While often engineered, fusion proteins can occur pathologically in nature, typically leading to malignancies:
*   **Chromosome translocation:** A part of a chromosome detaches and fuses with another region on the same or a different chromosome.
*   **Pathological Consequence:** This creates an abnormal fusion gene whose resulting fusion protein often possesses dysregulated or hyperactive functioning, frequently serving as an oncogene driving cancer progression.

#### Applications in Recombinant DNA Technology
In modern biochemistry and genetics, engineering fusion proteins serves multiple critical functions ranging from drug production to cellular imaging.

**1. Enhanced Expression of Therapeutic Proteins**
By fusing a eukaryotic gene to a highly expressed bacterial gene sequence (including its Shine-Dalgarno sequence and initial codons), the efficiency of translation in bacterial hosts is massively amplified. 
*   **Example:** Production of therapeutic human insulin in *E. coli* often utilizes fusion protein technology to ensure high yield and stability of the product before it is cleaved into its active form.

**2. Protein Purification (Affinity Tagging)**
A target protein can be fused with a specific "tag" that binds tightly to a specialized column, allowing for rapid and highly pure extraction from a crude cell lysate. Once isolated, the tag is typically cleaved off by a specific protease positioned at the junction.

| Fusion Tag / Marker | Molecular Mass (kDa) | Binding Ligand for Purification |
| :--- | :--- | :--- |
| **Glutathione-S-transferase (GST)** | 26 | Glutathione |
| **Protein A** | 59 | Fc portion of IgG |
| **Maltose-binding protein** | 41 | Maltose |
| **Hexahistidine (His)6** | 0.8 | Ni2+ (Nickel) |
| **Chitin-binding domain** | 5.7 | Chitin |

**3. Cellular Localization and Visualization**
To understand a protein's function, researchers must often determine its location within the cell. 
*   **Green fluorescent protein (GFP):** A target gene is fused to the GFP gene (derived from the jellyfish *Aequorea victoria*). The resulting fusion protein exhibits intrinsic fluorescence without needing extra cofactors (except oxygen), allowing direct visualization of the protein's movement and localization in living cells using fluorescence microscopy.

**4. [[Immunofluorescence]] and Immunoprecipitation**
If a GFP tag alters the protein's native function or size too much, researchers use smaller epitope tags (short peptide sequences).
*   Commercially available fluorescent [[antibodies]] specifically recognize and bind to this epitope tag, allowing indirect visualization of the protein in fixed cells or precipitating the protein out of a solution to study protein-protein interactions.

#### Mnemonic for Fusion Protein Principles
To remember the core concepts of engineered fusion proteins, think **FUSE**:
*   **F** - **Frameshift** avoided (sequences must be perfectly in-frame)
*   **U** - **United** genes (two distinct genes combined)
*   **S** - **Stop codon** removed from the first gene
*   **E** - **Expression** and Extraction enhanced (via tags and bacterial promoters)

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
