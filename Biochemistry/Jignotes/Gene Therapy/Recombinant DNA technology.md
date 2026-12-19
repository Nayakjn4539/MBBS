---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 778
---
### Recombinant DNA Technology

Recombinant DNA technology, often referred to as genetic engineering, involves the artificial modification of the genetic constitution of a living cell by introducing foreign DNA through experimental techniques. It allows for the isolation, manipulation, and amplification of specific DNA sequences.

#### Basic Tools of Genetic Engineering
To construct a recombinant DNA molecule (or [[chimeric DNA]]), three primary tools are required:

**1. Enzymes**
Enzymes serve as the "molecular toolkit" for manipulating DNA.

| Enzyme | Function |
| :--- | :--- |
| **[[Restriction Endonuclease#Restriction Endonucleases\|Restriction endonucleases]]** | Act as "molecular scissors" to cut double-stranded DNA at specific palindromic sequences. They can produce staggered/sticky ends (e.g., *EcoRI*) or blunt ends (e.g., *HaeIII*). |
| **DNA ligase** | The "molecular glue" that covalently joins DNA fragments by forming phosphodiester bonds. |
| **[[Reverse transcriptase]]** | Synthesizes complementary DNA (cDNA) from an RNA template (e.g., from mRNA). |
| **DNA polymerase I** | Synthesizes double-stranded DNA from a single-stranded DNA template. |
| **S1 nuclease** | Degrades single-stranded DNA (used to remove the hairpin loop during cDNA synthesis). |
| **[[Alkaline phosphatase]]** | Removes 5'-phosphate groups from DNA to prevent self-ligation of vectors. |

**2. Cloning Vectors (Vehicle DNA)**
A cloning vector is a carrier DNA molecule that can self-replicate inside a host cell. The foreign DNA is attached to it for amplification.

*Mnemonic to remember vectors in increasing order of insert size capacity:*
**P**lease **P**lay **C**ello **B**efore **Y**ou
*   **P**lasmids (< 10 kb)
*   **P**hages (10 - 25 kb)
*   **C**osmids (35 - 50 kb)
*   **B**ACs (50 - 250 kb)
*   **Y**ACs (500 - 3000 kb)

| Vector | Host Cell | Insert Capacity |
| :--- | :--- | :--- |
| **[[Recombinant DNA technology and polymerase chain reaction\|Plasmids]]** (e.g., pBR322) | *Escherichia coli* | 0.01 – 10 kb |
| **[[Bacteriophages]]** (e.g., Phage λ) | *Escherichia coli* | 10 – 25 kb |
| **Cosmids** | *Escherichia coli* | 35 – 50 kb |
| **Bacterial artificial chromosomes** (BAC) | *Escherichia coli* | 50 – 250 kb |
| **Yeast artificial chromosomes** (YAC) | *Saccharomyces cerevisiae* | 500 – 3000 kb |

**3. Passenger DNA (Foreign DNA)**
This is the specific DNA sequence to be cloned. It can be:
*   **cDNA**: Derived from mRNA using reverse transcriptase (lacks introns).
*   **Synthetic DNA**: Chemically synthesized oligonucleotides.
*   **Genomic DNA fragments**: Produced by restriction enzyme digestion.

#### Steps in Recombinant DNA Technology
1.  **Isolation:** Extract the specific target DNA and the vector DNA.
2.  **Cleavage:** Cut both the foreign DNA and the vector with the *same* restriction endonuclease to generate complementary sticky ends.
3.  **Ligation:** Mix the cut DNA fragments and use DNA ligase to seal the nicks, creating a recombinant DNA molecule.
4.  **Transformation/Transfection:** Introduce the recombinant vector into a host cell (e.g., *E. coli* or yeast). 
5.  **Screening and Selection:** Identify the host cells that successfully took up the recombinant vector (often using antibiotic resistance genes or blue-white screening).
6.  **Expression:** Culture the host cells to amplify the DNA or produce the target therapeutic protein.

> [!warning] Diagram Alert
> flowchart showing isolation of human dna and plasmid vector cutting with restriction enzymes ligation and transformation into bacterial host cell

#### Clinical Applications of Recombinant DNA Technology
*   **Therapeutic Proteins:** Mass production of hormones and proteins such as recombinant insulin (Humulin), [[Somatotropes|human growth hormone]], tissue plasminogen activator (tPA), and [[erythropoietin]].
*   **Vaccines:** Production of safe, recombinant subunit vaccines like the [[Hepatitis B vaccine]] and Human papillomavirus vaccine.
*   **Diagnostic Tools:** Development of DNA probes for identifying infectious agents (e.g., HIV) and detecting genetic diseases (e.g., [[Sickle Cell Anemia\|sickle cell anemia]], [[cystic fibrosis]]) via techniques like [[Recombinant DNA technology and polymerase chain reaction|Southern blotting]] and polymerase chain reaction.
*   **Forensics:** Identifying individuals using DNA fingerprinting based on restriction fragment length polymorphisms (RFLPs) and variable number tandem repeats (VNTRs).

---

### Gene Therapy

Gene therapy is the targeted insertion, alteration, or removal of genes within an individual's cells to treat or cure a disease. It aims to correct the root molecular cause of genetic disorders.

#### Types of Gene Therapy
1.  **Somatic cell gene therapy:** Therapeutic genes are transferred into somatic (non-reproductive) cells (e.g., bone marrow, lungs, liver). The genetic changes are *not* passed to the patient's offspring. This is the currently accepted and actively researched form of therapy.
2.  **Germline gene therapy:** Genes are introduced into reproductive cells (sperm or egg). The changes would be heritable. Due to severe ethical, safety, and technical concerns, this is currently prohibited in humans.

#### Approaches to Gene Delivery
Gene therapy requires a reliable method to deliver the therapeutic DNA into target cells. 

*   **Ex vivo gene therapy:** Cells (like hematopoietic stem cells) are extracted from the patient, cultured in the lab, transfected with the therapeutic gene using a vector, selected for successful transformation, and then re-infused back into the patient.
*   **In vivo gene therapy:** The therapeutic gene is delivered directly into the patient’s body (e.g., injected into the bloodstream or specific organ like the retina or lungs) using viral or non-viral vectors.

> [!warning] Diagram Alert
> illustration comparing ex vivo gene therapy cell extraction and re-infusion versus in vivo gene therapy direct vector injection into the patient

#### Gene Transfer Vehicles (Vectors)
Efficient delivery requires vectors to bypass cellular barriers and integrate or express the new DNA.

**Viral Vectors**
Viruses are genetically modified to remove their disease-causing properties while retaining their ability to infect cells and unload genetic material.
*   **Retroviruses:** Integrate their DNA directly into the host genome. Best for dividing cells. (Risk: insertional mutagenesis potentially leading to leukemia).
*   **Adenoviruses:** Do not integrate into the host genome (remain episomal); capable of infecting non-dividing cells. Elicit a strong immune response.
*   **Adeno-associated viruses (AAV):** Small, safe viruses that cause no known human diseases. Do not elicit a strong immune response and provide stable, long-term expression.
*   **Herpes simplex viruses:** Highly specific neurotropic viruses, making them ideal for targeting neurons.

**Non-Viral Vectors**
*   **[[Liposomes]] (Lipoplexes):** Artificial lipid spheres containing the therapeutic DNA that fuse with the cell membrane. Safer and less immunogenic but have lower transfection efficiency.
*   **Gene gun (Biolistics):** DNA-coated gold particles are shot directly into tissues.
*   **Electroporation:** Uses electrical pulses to create transient pores in cell membranes for DNA entry.

#### Advanced Gene Editing & Silencing Technologies
Sometimes, adding a functional gene isn't enough (e.g., in dominant-negative mutations where the mutant protein causes harm). In these cases, the mutant gene must be fixed or silenced.

*   **[[CRISPR-Cas9]]:** A revolutionary genome-editing tool derived from bacterial immune systems. It utilizes a guide RNA to direct the Cas9 endonuclease to a precise genomic location, creating a double-strand break. This allows for targeted gene knockout, gene insertion, or precise correction of mutations.
*   **RNA interference (RNAi):** Uses small interfering RNA (siRNA) or [[Micro-RNA|microRNA]] (miRNA) to bind to specific target mRNA, triggering its degradation and effectively silencing the expression of the mutant gene.
*   **Antisense therapy:** Employs single-stranded oligonucleotides complementary to the target mRNA to block translation physically.
*   **[[Ribozymes]]:** Catalytic RNA molecules that act as "molecular scissors" to specifically cleave mutant mRNA transcripts.

#### Clinical Successes and Targets
*   **[[Severe combined immunodeficiency]] (SCID):** The first successful human gene therapy (1990) treated a 4-year-old girl with ADA-SCID by inserting the adenosine deaminase gene into her T-lymphocytes *ex vivo*.
*   **Leber congenital amaurosis:** An inherited blinding disease successfully treated *in vivo* using an AAV vector delivering a functional RPE65 gene directly into the retina.
*   **Cancer Therapy:**
    *   **Suicide gene therapy:** Tumor cells are infected with a vector carrying the thymidine kinase gene from the Herpes Simplex Virus. The patient is then given the prodrug [[Valganciclovir|ganciclovir]], which the viral thymidine kinase converts into a toxic nucleotide analog, selectively killing the cancer cells.
    *   **Tumor-suppressor restoration:** Inserting functional wild-type p53 gene into cancer cells to induce [[apoptosis]] or halt cell division.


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
