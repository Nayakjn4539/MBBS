---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 474
---

# Meister Cycle

### Meister Cycle (Gamma-Glutamyl Cycle)

**Overview and Significance**
* The Meister Cycle, also widely known as the Gamma-Glutamyl Cycle, is a specialized biochemical pathway designed for amino acid absorption across cell membranes.
* It is specifically responsible for the active transport and cellular uptake of neutral amino acids.
* The cycle is highly active in three primary locations: the intestine, the kidney tubules, and the brain.
* The central molecule driving this transport mechanism is the tripeptide [[Glutathione]] (GSH).
* Glutathione itself is an atypical tripeptide composed of three amino acids: [[glutamic acid]], [[cysteine]], and [[glycine]]. 

> [!warning] Diagram Alert
> flowchart of the Meister Cycle showing the transport of an amino acid across the cell membrane using glutathione and the subsequent regeneration of glutathione utilizing 3 ATP molecules

**Energetics of the Cycle**
* The Meister Cycle is a highly energy-dependent transport process.
* Transporting **one** [[amino acid]] molecule into the cell and completely regenerating the Glutathione molecule consumes **3 [[Adenosine Triphosphate|ATP]]** molecules.

**Clinical Relevance and Associated Disorders**
* **Oxoprolinuria (5-Oxoprolinuria):** This is the primary metabolic disorder associated with a breakdown in the Meister Cycle.
* **Enzyme Defect:** The condition is caused by a genetic deficiency of the enzyme 5-Oxoprolinase, which halts the proper regeneration of Glutathione and leads to the accumulation and urinary excretion of 5-oxoproline.

**Summary Table: Key Features of the Meister Cycle**

| Feature | Description |
| :--- | :--- |
| **Alternative Name** | Gamma-Glutamyl Cycle |
| **Primary Function** | Transport/absorption of neutral amino acids |
| **Major Sites of Action** | Intestine, kidney tubules, and brain |
| **Key Transporter Molecule** | Glutathione (GSH) |
| **Energy Requirement** | 3 ATP per amino acid transported |
| **Associated Clinical Disorder** | Oxoprolinuria |
| **Defective Enzyme in Disorder** | 5-Oxoprolinase |

**Mnemonics for Easy Recall**

To remember the key locations where the Meister Cycle operates, use the mnemonic **"KIB"**:
* **K** - Kidney tubules
* **I** - Intestine
* **B** - Brain

To remember the amino acid components of Glutathione (the driver of the cycle), use **"GluCyG"**:
* **Glu** - Glutamic acid
* **Cy** - Cysteine
* **G** - Glycine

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
