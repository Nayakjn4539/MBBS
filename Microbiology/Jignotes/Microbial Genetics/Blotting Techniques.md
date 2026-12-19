---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 80
---

# Blotting Techniques

### Definition and Principle
A **blot** in [[Recombinant DNA technology and polymerase chain reaction\|molecular biology]] refers to a method of transferring macromoleculesâ€”such as [[DNA]], RNA, or [[Protein|proteins]]â€”from a gel onto a solid carrier matrix, such as a nitrocellulose membrane or a nylon membrane. Following the transfer, the target molecules are detected using specific nucleic acid probes (for DNA or RNA) or an enzyme immunoassay (for proteins).

> [!warning] Diagram Alert
> flowchart showing the basic steps of blotting techniques from gel electrophoresis to membrane transfer and final detection

### Types of Blotting Techniques

| **Blotting Technique** | **Target Molecule** | **Detection Method** |
| :--- | :--- | :--- |
| **Southern blot** | DNA | Radioactive or Labeled DNA probes |
| **Northern blot** | RNA | Nucleic acid probes |
| **Western blot** | Proteins / [[Antibody]] | Enzyme immunoassay |

*(Mnemonic to remember the target molecules for each blot: **SNoW DROP**)*
*   **S**outhern = **D**NA
*   **N**orthern = **R**NA
*   **o** = **o** (nothing)
*   **W**estern = **P**rotein

---

### 1. [[Recombinant DNA technology and polymerase chain reaction|Southern Blotting]]
Named after its inventor, Edwin Mellor Southern, this is a highly sensitive technique used to identify specific DNA fragments via DNA:DNA hybridization. 

*   **Key Steps in Southern Blotting:**
    1.  **Digestion:** DNA preparations extracted from bacterial isolates are subjected to restriction endonuclease digestion to create smaller DNA fragments.
    2.  **Separation:** The fragments are separated based on size using agarose gel electrophoresis.
    3.  **Transfer:** The separated restriction fragments are transferred (blotted) onto a nitrocellulose membrane or nylon membrane that permanently binds the DNA.
    4.  **Denaturation:** The DNA bound to the membrane is denatured, converting it into single-stranded DNA (linear sequences) to prepare it for binding.
    5.  **Hybridization:** The membrane is exposed to labeled or radioactive single-stranded DNA probes. These probes identify the restriction fragments containing homologous sequences (loci) by complementation to the bound single-stranded fragments.
    6.  **Detection:** The resulting radioactive double-stranded segments are visualized and detected by exposing the membrane to an X-ray film.
*   **Clinical Application:** Used heavily in ribotyping as a sub-typing method to identify and characterize microbial strains and isolates associated with epidemiological outbreaks.

### 2. Northern Blotting
*   This technique is an adaptation of the blotting principle used specifically to analyze and detect RNA molecules (immunoblotting for RNA).
*   It relies on transferring RNA to a membrane and using complimentary nucleic acid probes to detect specific gene expression.

### 3. Western Blotting
*   This technique is used for the detection of specific proteins or Antibody from a clinical sample.
*   Following separation and transfer to a carrier membrane, the proteins are detected using a specific enzyme immunoassay.
*   **Clinical Applications:** It is a vital supplementary diagnostic tool known for high specificity. Western blot formats are commercially available to detect Antibody in various infectious diseases, including:
    *   [[HIV  AIDS|HIV]] (Human Immunodeficiency Virus)
    *   Lyme's disease
    *   Herpes simplex virus infection
    *   [[Cysticercosis]]
    *   Hydatid disease
    *   [[Toxoplasmosis]]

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
