---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 69
---

# Transformation

### Transformation in Bacterial Genetics

**Transformation** is a mechanism of horizontal gene transfer in which a recipient bacterial cell takes up free, naked extracellular DNA fragments released from a lysed donor bacterium and integrates it into its own bacterial chromosome. 

#### Competence
For transformation to occur, the recipient bacterium must be in a specific physiological state known as **competence**. 
*   **Competence factors**: Specialized surface proteins expressed by competent bacteria that facilitate the binding and uptake of DNA. 
*   **Source Specificity**: 
    *   Some bacteria (e.g., *Streptococcus pneumoniae*) express competence factors that allow them to take up any DNA fragment irrespective of the source. 
    *   Other bacteria (e.g., *[[Haemophilus influenzae]]*) only take up DNA from closely related bacterial species.

> **Mnemonic for Naturally Competent Bacteria:**
> **"SHiN"**
> **S** – *Streptococcus pneumoniae*
> **H** – *Haemophilus influenzae*
> **N** – *Neisseria species*
> *(Note: *Bacillus species* are also capable of natural transformation).*

#### Griffith’s Experiment (Discovery of Transformation)
The concept of transformation was first demonstrated by **Frederick Griffith** in 1928 using *Streptococcus pneumoniae* (Pneumococcus) and mice. This experiment proved the existence of a **"transforming principle"** (later identified as DNA) that could transfer genetic traits.

| Injected Strain(s) | Encapsulation Status | Outcome in Mouse | Bacteria Recovered from Blood |
| :--- | :--- | :--- | :--- |
| **Live Type I (Smooth/S)** | Capsulated (Virulent) | **Dies** | Live Capsulated Type I |
| **Live Type II (Rough/R)** | Non-capsulated (Avirulent) | **Survives** | None |
| **Heat-killed Type I (S)** | Capsulated (Dead) | **Survives** | None |
| **Live Type II (R) + Heat-killed Type I (S)** | Mixed | **Dies** | **Live Capsulated Type I** |

*In the final scenario, the live non-capsulated bacteria took up the free [[DNA]] from the dead capsulated bacteria, transforming themselves into a virulent, capsulated strain.*

#### Mechanism and Steps of Transformation
The process of acquiring and integrating exogenous DNA occurs in a highly coordinated sequence of events:

1.  **DNA Binding**: A long double-stranded DNA (dsDNA) fragment from a lysed donor cell comes into contact with a competent recipient bacterium. It binds strongly to a specific **DNA-binding protein** located on the bacterial surface.
2.  **Nicking**: The bound dsDNA is cleaved or nicked by a surface **nuclease enzyme**.
3.  **Strand Degradation**: One of the two DNA strands is degraded by recipient cell **exonucleases**.
4.  **Internalization**: The surviving single DNA strand associates with a **competence-specific protein** to protect it from degradation. It is then actively internalized into the cytoplasm, a process requiring [[Adenosine Triphosphate|ATP]] (energy expenditure).
5.  **Integration**: The single-stranded DNA aligns with a homologous region on the **host DNA**. It is integrated into the host's genome replacing the existing native sequence via **homologous recombination**. 

> [!warning] Diagram Alert
> mechanism of bacterial transformation showing extracellular double-stranded dna binding to a competent cell receptor, degradation of one strand, internalization of the single strand, and homologous recombination into the host bacterial chromosome

#### Clinical and Scientific Significance
*   **Spread of Virulence**: Transformation facilitates the transfer of [[Bacillus Anthracis#Virulence Factors|virulence factors]] (e.g., genes coding for a polysaccharide capsule that prevents [[Phagocytosis|phagocytosis]]).
*   **[[Enterococcal infections#Antimicrobial Resistance|Antimicrobial Resistance]]**: Uptake of exogenous DNA plays a significant role in acquiring mutated genes, leading to the spread of [[drug resistance]] (e.g., altered penicillin-binding proteins in *Streptococcus pneumoniae*).
*   **Genetic Engineering**: Transformation is artificially induced in laboratory settings (using chemicals or electroporation) to introduce plasmid vectors into bacterial cells (like *[[Escherichia coli]]*) for [[recombinant DNA technology]].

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
