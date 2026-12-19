---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 76
---

### DNA Recombinant Technology

**DNA Recombinant Technology** (also known as **Genetic Engineering**) is the deliberate modification of an organism's genetic information by directly altering its nucleic acid genome. It involves isolating a specific gene that codes for a desired protein from one organism and inserting it into a suitable vector, which is then cloned and expressed in a host cell. 

#### Key Components Required
*   **Target DNA**: The specific gene or sequence isolated from an organism that codes for the desired protein.
*   **[[Restriction Endonuclease#Restriction Endonucleases|Restriction endonucleases]]**: Microbial enzymes (e.g., Eco RI, Hind III) that act as molecular scissors. They cleave double-stranded DNA at specific oligonucleotide sequences to produce smaller fragments with sticky or blunt ends.
*   **Vectors**: Small pieces of DNA used as carriers to transport the foreign DNA fragment into a host cell. Common examples include **plasmids** and **temperate bacteriophages**.
*   **DNA ligase**: An enzyme that acts as molecular glue, covalently sealing the desired DNA fragment into the vector.
*   **Host cell**: The target organism, usually **[[Escherichia coli]]** or baker's yeast, which receives the recombinant DNA and acts as a factory to replicate the gene and synthesize the desired protein.

#### Steps in Recombinant DNA Technology
1. **Extraction and Cleavage**: DNA is extracted from the source microorganism or human cell and treated with **restriction endonucleases** to cut the DNA into a mixture of precise fragments.
2. **Isolation**: The specific DNA fragment containing the desired gene is isolated from the mixture.
3. **Ligation**: The isolated gene is covalently inserted into a suitable **vector** (such as a plasmid) that has been cleaved by the same restriction enzyme. **DNA ligase** seals the molecule, creating a **recombinant DNA molecule**.
4. **Transformation**: The recombinant vector is introduced into a suitable **host cell** (e.g., *Escherichia coli*) through a process called **[[transformation]]**.
5. **Cloning and Expression**: The host cells containing the recombinant molecule are cultured on a suitable medium. As the host cells multiply, the foreign gene is cloned and expressed, resulting in the production of large quantities of the specific protein.

> [!warning] Diagram Alert
> flowchart showing the sequence of steps in recombinant dna technology, starting from isolation of target dna and plasmid vector, cleavage by restriction endonucleases, ligation by dna ligase, transformation into a host cell, and final cloning/multiplication

#### Medical and Clinical Applications
The ability to clone genes and express them in microorganisms has revolutionized medicine by enabling the preparation of desired proteins in pure forms, in massive quantities, and at a reasonable cost.

| Category | Specific Applications & Examples |
| :--- | :--- |
| **Vaccine Production** | Certain viral components are produced using recombinant technology. For example, the gene coding for **[[Hepatitis B\|HBsAg]]** is inserted into baker's yeast to produce the **[[hepatitis B vaccine]]**. It is also used to produce the **human papillomavirus vaccine** (HPV vaccine). |
| **Therapeutic Proteins** | Mass production of proteins critical for patient therapy. Examples include **[[Somatotropes\|human growth hormone]]**, **[[insulin]]**, **[[interferons]]**, **interleukin-2**, **tumor necrosis factor**, and **factor VIII**. |
| **Diagnostic Antigens** | Production of highly purified antigens used in diagnostic laboratory kits (e.g., antigens used in **[[Enzyme-Linked Immunosorbent Assay\|ELISA]]** to detect specific antibodies). |
| **Gene Therapy** | Used to cure genetic diseases by replacing a patient's defective gene with a normal, functional gene using engineered viral vectors. |
| **Transgenic Animals** | Artificial introduction of foreign DNA into animal genomes (transfection) to create genetically modified organisms (e.g., transgenic mice) used for studying diseases and biotechnological applications. |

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
