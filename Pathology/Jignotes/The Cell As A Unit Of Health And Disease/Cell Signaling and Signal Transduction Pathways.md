---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 16
---

# Cell Signaling and Signal Transduction Pathways

### **Overview of Cell Signaling**
*   **Intercellular communication** is essential to multicellular organisms, with **extracellular signals** determining whether a cell lives or dies, remains quiescent, or proliferates.
*   Cells respond to various stimuli, which can be broadly classified into:
    *   *Danger and pathogens*: Cells possess an innate capacity to sense and respond to damaged cells (danger signals) as well as foreign invaders like microbes.
    *   *Cell-cell contacts*: Mediated through **adhesion molecules** and/or **[[gap junctions]]**.
        *   **Gap junction signaling** is accomplished between adjacent cells via hydrophilic **connexon channels** that permit the movement of small ions (e.g., calcium), metabolites, and **second messenger molecules** (e.g., **[[Adenylyl Cyclase-cAMP System|cAMP]]**).

### **Categories of Signaling Receptors**
*Receptor-mediated signaling* involves various types of receptors that recognize specific ligands to initiate an intracellular response. 

| **Receptor Type** | **Characteristics and Function** |
| :--- | :--- |
| **Nonreceptor tyrosine kinase** | Receptors that lack intrinsic kinase activity; they rely on associated intracellular kinases (like **Janus kinases** or JAKs) to transmit signals. Examples include receptors for cytokines (IL-2, IL-3, interferons) and growth hormone. |
| **Receptor tyrosine kinase (RTK)** | Binding of a ligand (e.g., **growth factor**) causes receptor dimerization and autophosphorylation of tyrosine residues, initiating downstream cascades. |
| **G-protein coupled receptor (GPCR)** | Seven-transmembrane proteins linked to **heterotrimeric G proteins**. They transduce signals via second messengers like **cAMP**. |
| **Nuclear receptors** | Intracellular receptors that bind lipid-soluble ligands (e.g., steroid hormones) and directly influence transcription within the nucleus. |
| **Notch receptor** | Recognizes a ligand on a distinct adjacent cell. Binding leads to receptor cleavage, yielding an **intracellular Notch** (**IC Notch**) fragment that enters the nucleus to influence the transcription of specific target genes. |
| **Wnt/Frizzled pathway** | Activation releases intracellular **β-catenin** from a protein complex that normally drives its constitutive degradation; the released **β-catenin** migrates to the nucleus to act as a transcription factor. |

> *Mnemonic to remember major signaling pathways/receptors*: **R**eally **G**ood **N**urses **N**otice **W**ounds (**R**TK, **G**PCR, **N**onreceptor tyrosine kinase, **N**uclear/Notch, **W**nt).

> [!warning] Diagram Alert
> illustration showing different categories of signaling receptors including gpcr, rtk, notch, and wnt pathways at the cell membrane

### **Intracellular Signal Transduction Pathways**
Once a receptor binds its ligand, it initiates a cascade of intracellular events known as **signal transduction**.

#### *RTK and RAS/MAPK Pathway*
*   Binding of a **growth factor** causes **receptor dimerization** and autophosphorylation of the receptor.
*   Adaptor (bridging) proteins couple the receptor to inactive GDP-bound **RAS protein**.
*   GDP is displaced in favor of GTP, yielding **active RAS**.
*   **Active RAS** interacts with and activates **RAF** (also known as MAP kinase kinase kinase).
*   **RAF** phosphorylates **mitogen-activated protein kinases** (**MAPK**), which then phosphorylate other cytoplasmic proteins and nuclear transcription factors (e.g., **MYC protein**), culminating in cellular responses like cell cycle progression.
*   The phosphorylated **RTK** can also bind other proteins, activating alternative pathways such as the **PI3K/AKT pathway** (**[[Insulin|Phosphatidylinositol 3-kinase]]**).
*   *Pathological significance*: The cascade is inactivated when **active RAS** hydrolyzes GTP back to GDP; mutations causing delayed GTP hydrolysis lead to augmented proliferative signaling and are common in cancers.

> [!warning] Diagram Alert
> flowchart showing signaling from a tyrosine kinase based growth factor receptor involving ras, raf, mapk, and pi3k pathways

#### *JAK/STAT Pathway*
*   Receptors lacking intrinsic tyrosine kinase activity transmit signals to the nucleus by activating **Janus kinases** (**JAKs**).
*   **JAKs** activate cytoplasmic transcription factors called **STATs** (**signal transducers and activators of transcription**).
*   Activated **STATs** enter the nucleus and activate gene transcription.

### **Modular Signaling Proteins, Hubs, and Nodes**
*   **Signal transduction** can be visualized as a networking phenomenon, a concept central to **computational biology** and **systems biology**.
*   **Nodes**: Protein-protein complexes in the signaling network.
*   **Hubs**: Biochemical events feeding into or emanating from these nodes.

### **Transcription Factors**
*   Most **signal transduction pathways** ultimately induce durable effects on cellular function by modulating **gene transcription**.
*   This occurs through the activation and/or nuclear localization of **[[Cellular Activation#Transcription Factors|transcription factors]]**.
*   *Key Examples*: 
    *   **Growth-promoting genes**: **MYC** and **JUN**.
    *   **Cell cycle–inhibiting genes**: **TP53**.
*   *Structure*: **Transcription factors** often contain modular domains that bind to DNA, small molecules (like steroid hormones), and intracellular regulatory proteins.
*   *Regulation*: They are controlled by posttranslational modifications like phosphorylation, which can result in:
    1.  Translocation from the cytoplasm into the nucleus.
    2.  Modification of transcription factor protein half-life.
    3.  Exposure of specific DNA binding motifs.
    4.  Promoting binding to components of the **RNA polymerase complex** to augment activity.

### **Growth Factors and Receptors**
*   **Growth factors** regulate cellular proliferation at steady state and in response to injury, when irreversibly damaged cells must be replaced.
*   Beyond growth, they also regulate activities including migration, differentiation, and synthetic capacity.
*   *Clinical Correlation*: Uncontrolled proliferation can result when growth factor activity is dysregulated or signaling pathways become constitutively active. 
*   Many growth factor pathway genes are **proto-oncogenes**; gain-of-function mutations convert them into **[[oncogenes]]**, leading to unfettered cell division and acting as precursors to malignancy.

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
