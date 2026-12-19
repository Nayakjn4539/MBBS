---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 827
---

# Receptor Tyrosine Kinases

### Receptor Tyrosine Kinases (RTKs)

**Overview**
* Receptor tyrosine kinases (RTKs) are a major class of cell-surface receptors that mediate the physiological actions of various hormones and growth factors.
* Unlike G protein-coupled receptors, RTKs possess intrinsic enzymatic activity—specifically, **[[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]]** activity—within their intracellular domains.
* Upon activation by a specific ligand, these receptors phosphorylate themselves and other target proteins on tyrosine residues, initiating complex intracellular signaling cascades.

**Structure of RTKs: The Insulin Receptor Model**
The insulin receptor serves as the classic and most thoroughly studied example of an enzyme-linked receptor tyrosine kinase.
* **Tetrameric Structure**: The receptor is a large protein complex (molecular weight ~300,000) composed of four subunits held together by **disulfide linkages**.
* **Alpha subunits**: Two alpha subunits lie entirely outside the cell membrane in the extracellular fluid and contain the highly specific binding sites for [[insulin]].
* **Beta subunits**: Two beta subunits penetrate through the cell membrane and protrude into the cytoplasm. These subunits contain the intrinsic tyrosine kinase domains.

> [!warning] Diagram Alert
> Schematic representation of the insulin receptor showing the extracellular alpha subunits, transmembrane beta subunits, disulfide bonds, and the intracellular tyrosine kinase domains

**Mechanism of Action**
The signaling cascade of RTKs involves several sequential steps to transduce an extracellular signal into a cellular response:
1. **Ligand Binding**: A hormone (e.g., insulin) binds to the extracellular alpha subunits of the receptor.
2. **Conformational Change & Autophosphorylation**: The binding alters the structural conformation of the receptor, which induces the intracellular beta subunits to phosphorylate each other on specific tyrosine residues. This self-activation process is known as **autophosphorylation**.
3. **Kinase Activation**: Autophosphorylation fully activates the local tyrosine kinase activity of the beta subunits.
4. **Phosphorylation of Substrates**: The activated kinase phosphorylates multiple other intracellular enzymes. The most prominent targets are a group of docking proteins called **insulin receptor substrates** (IRS), such as IRS-1, IRS-2, and IRS-3. Different types of IRS are expressed in varying tissues.
5. **Downstream Cascades**: The phosphorylated IRS proteins serve as docking sites to recruit and activate additional downstream enzymes, leading to multiple divergent signaling branches:
    *   **Phosphoinositide 3-kinase (PI3K) / Akt kinase Pathway**: Mediates most of the metabolic actions of insulin, including the rapid translocation of [[glucose transporters]] (e.g., GLUT4) to the cell membrane for glucose uptake, as well as promoting glycogen synthesis, protein synthesis, and fat synthesis.
    *   **Mitogen-activated protein kinase (MAPK) Pathway**: Primarily mediates mitogenic and growth-promoting effects, regulating gene expression and cell proliferation.

### Tyrosine Kinase-Associated Receptors (JAK-STAT Pathway)

Some hormone receptors do not possess intrinsic enzymatic activity themselves but still rely on tyrosine phosphorylation. They achieve this by physically associating with free cytoplasmic tyrosine kinases. 

* **Hormone Examples**: [[Leptin]], [[Growth hormone]] (GH), [[Prolactin]], and [[Erythropoietin]]. These utilize the Cytokine receptor family.
* **Mechanism of Action**:
    1. The hormone (e.g., leptin) binds to the extracellular portion of its receptor (e.g., leptin receptor), causing receptor dimerization or a conformational shift.
    2. This structural shift enables the phosphorylation and activation of intracellular associated enzymes, most notably the **Janus kinase** (e.g., JAK2) family.
    3. Activated JAK2 phosphorylates other tyrosine residues within the receptor-JAK2 complex.
    4. These phosphotyrosines act as specific binding sites for **Signal transducer and activator of transcription** (STAT) proteins.
    5. STAT proteins are subsequently phosphorylated by JAK, form dimers, and translocate into the nucleus.
    6. Within the nucleus, they regulate the transcription of specific target genes to initiate protein synthesis and mediate slow, long-term cellular effects. (Note: JAK2 can also simultaneously activate the PI3K and MAPK pathways for more rapid responses).

### Major Hormones Utilizing Tyrosine Kinase Pathways

| Receptor Type | Key Hormones / Ligands | Primary Downstream Effectors |
| :--- | :--- | :--- |
| **Intrinsic Receptor Tyrosine Kinases** | Insulin, Insulin-like growth factor 1 (IGF-1), Epidermal growth factor (EGF), Platelet-derived growth factor (PDGF) | Insulin receptor substrates (IRS), PI3K, Akt, MAPK |
| **Tyrosine Kinase-Associated Receptors** | Growth hormone, Prolactin, Leptin, Erythropoietin, Cytokines | JAK kinases, STAT proteins |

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
