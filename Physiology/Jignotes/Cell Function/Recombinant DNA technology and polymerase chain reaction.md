---
status: pending
tags: []
subject: Physiology
topic: Cell Function
up: 38
---

# Recombinant DNA technology and polymerase chain reaction

### Recombinant DNA Technology

Recombinant DNA technology in genetic engineering is the methodical process in which a specific DNA fragment of interest is transferred from one organism into a self-replicating genetic element, such as a bacterial plasmid. This process essentially involves the cutting, modifying, and joining of DNA molecules utilizing specific enzymes like DNA ligase. 

> [!warning] Diagram Alert
> Flowchart illustrating the 4 stages of recombinant DNA technology showing a human gene being inserted into a bacterial plasmid and cloned within a host cell

#### Stages of Recombinant DNA Technology
The entire procedure of genetic recombination and cloning is executed in four sequential stages:

1. **Stage 1: Creation of a Gene Copy** 
   This initial stage focuses on isolating and creating a copy of the essential gene required for the process. This can be achieved through three primary methods:
   * Making a copy of the gene directly from its mRNA.
   * Synthesizing the gene artificially in a laboratory.
   * Chopping a segment of [[DNA]] utilizing restriction enzymes and actively searching for the desired gene fragment.
2. **Stage 2: Joining the Gene to a Vector**
   The generated gene is attached to a vector molecule (a DNA molecule used as a vehicle to carry foreign genetic material). Common vectors include plasmids, [[bacteriophages]], and cosmids.
3. **Stage 3: Introduction into the Host Cell**
   The vector DNA containing the newly attached gene is introduced into the host cell. This newly formed structure is known as [[chimeric DNA]] or recombinant DNA.
4. **Stage 4: Cloning of Chimeric DNA**
   The chimeric DNA housed within the vector is introduced into bacterial cells through a process known as transfection. The host cell naturally multiplies, causing the multiplication of the chimeric DNA vector. This leads to the production of a massive number of identical target cloned DNA molecules. Finally, the cloned DNA is released from the vector via cleavage, isolated, characterized, and prepared for its clinical or research purpose.

> **Mnemonic for Stages of Recombinant DNA Technology:**
> **C**ats **J**ump **I**n **C**ircles
> * **C**reate (Create a copy of the gene)
> * **J**oin (Join the gene to a vector)
> * **I**ntroduce (Introduce vector into host cell)
> * **C**lone (Clone the chimeric DNA)

#### Common Vectors Used in Cloning
| Vector Type | Description / Application |
| :--- | :--- |
| **Plasmids** | Circular, double-stranded DNA molecules commonly found in bacteria; frequently used for standard cloning. |
| **Bacteriophages** | Viruses that infect bacteria; useful for cloning larger fragments of DNA. |
| **Cosmids** | Hybrid vectors that combine features of plasmids and phage vectors, allowing for even larger DNA insertions. |

***

### [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)

Polymerase chain reaction is a revolutionary technique conceived by Kary Mullis designed to copy DNA and synthesize extremely large amounts of a specific target DNA. 

#### Characteristics and Clinical Uses of PCR
* **High Sensitivity:** [[PCR]] is an exceptionally sensitive diagnostic tool. It is capable of detecting the presence of even a single molecule of DNA in a sample. 
* **Diagnostic Applications:** Because of its rapid amplification capabilities, PCR is widely utilized in modern medicine for:
  * Quick diagnosis of infectious diseases such as [[AIDS]].
  * DNA fingerprinting for forensic and medical analysis.
  * Sex identification procedures.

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
