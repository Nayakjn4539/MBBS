---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 5
---
# Gene Editing

### Gene Editing: The CRISPR/Cas9 Technology

Gene editing is a revolutionary molecular technology that allows for the highly specific alteration of genomic sequences. The most prominent and widely utilized method is the CRISPR/Cas9 system, which has been repurposed from a natural defense mechanism found in microbiology. 

In nature, bacteria utilize CRISPR (clustered regularly interspersed short palindromic repeats) sequences alongside the Cas9 nuclease to protect themselves against invading phages and plasmids. The bacterial genome transcribes CRISPR sequences from previous pathogenic encounters into guide RNA to target and destroy the [[DNA]] of the invader. 

> [!warning] Diagram Alert
> mechanism of CRISPR/Cas9 gene editing showing the guide RNA binding to the Cas9 nuclease, targeting a specific DNA sequence, creating a double-stranded break, and the subsequent NHEJ and HDR repair pathways

#### Components of the CRISPR/Cas9 System
The clinical and experimental application of this system relies on two primary components introduced into cells:
*   **guide RNA (gRNA)**: An artificial RNA sequence containing a constant region that binds to the [[Enzyme|enzyme]] and a variable sequence of approximately 20 bases. The variable region is complementary to the specific targeted DNA sequence and forms a heteroduplex with it.
*   **Cas9**: A nuclease protein that acts as molecular scissors to cleave the bound DNA.

#### Mechanism of Action and DNA Repair
Once the gRNA binds to Cas9, the complex locates the homologous genomic sequence. The Cas9 nuclease then induces highly specific double-stranded DNA breaks at the site of gRNA binding. 

Following the cleavage, the cell attempts to fix the break using one of two primary DNA repair pathways:

| DNA Repair Pathway | Mechanism & Outcome | Precision |
| :--- | :--- | :--- |
| **Nonhomologous end joining (NHEJ)** | The broken ends are fused back together without a template, leading to random disruptive [[mutations]] (insertions or deletions). | Low (Error-prone) |
| **Homology-directed repair (HDR) / Homologous recombination** | A supplied donor DNA template is used to guide the repair, introducing new genetic material into the target site. | High (Precise) |

*Mnemonic to remember the repair pathways:* 
**NHEJ** = **N**o **H**omology, **E**rrors **J**oin (creates random knockout mutations).
**HDR** = **H**omology **D**irects **R**epair (creates precise knock-in edits).

#### Applications in Medicine and Pathology
The CRISPR/Cas9 system boasts a remarkable specificity that is up to 10,000-fold better than previous gene editing systems. This has led to immense excitement and numerous applications in biomedical science:
*   **Disease Modeling**: Inserting specific mutations into cells and tissues to accurately model human cancers and other genetic diseases.
*   **Transgenic Models**: Rapidly generating transgenic animal models from edited [[Gene Editing|embryonic stem cells]].
*   **Therapeutic Editing**: Selectively editing and correcting mutations that cause hereditable disease.

#### Ethical Considerations
While the therapeutic potential is vast, the ease and precision of CRISPR technology have sparked vigorous ethical debates. The primary concern revolves around the potential to use this highly specific system to eliminate supposedly undesirable traits or engineer so-called "desirable" traits in the human germline. 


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
