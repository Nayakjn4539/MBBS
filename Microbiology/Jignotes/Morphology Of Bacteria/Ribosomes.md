---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 37
---

# Ribosomes

### Ribosomes in Bacteria

**Ribosomes** are the most numerous intracellular structures in most bacteria and serve as the essential centers for **protein synthesis**. 

#### Composition and Structure
*   **Chemical Nature**: They are complex structures composed of **[[Transcription|ribosomal RNA]]** (**rRNA**) and numerous **ribosomal proteins**.
*   **Size**: They measure approximately 10–20 nm in size.
*   **Sedimentation Constant**: Bacterial ribosomes have a sedimentation constant of **70S** (where "S" stands for **Svedberg units**). This distinguishes them from the larger **80S ribosomes** found in the cytoplasm of eukaryotic cells.

#### Subunits
The **[[Ribosome|70S ribosome]]** is made up of two distinct subunits:
*   **30S subunit**: The smaller subunit, which contains **16S rRNA**.
*   **50S subunit**: The larger subunit, which contains **23S rRNA** and **5S rRNA**.

#### Function and Polysome Formation
*   **Translation**: Ribosomes translate the genetic codons carried by **mRNA** into specific **peptide sequences**.
*   **Polysomes**: During active protein synthesis, multiple ribosomes integrate along linear strands of **mRNA** to form clusters known as **polysomes** (or polyribosomes), which allow for the efficient and rapid synthesis of proteins.

> [!warning] Diagram Alert
> Structure of the bacterial 70S ribosome showing the 30S and 50S subunits attached to an mRNA strand, forming a polysome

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
