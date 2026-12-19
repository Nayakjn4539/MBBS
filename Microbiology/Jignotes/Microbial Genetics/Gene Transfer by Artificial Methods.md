---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 74
---

# Gene Transfer by Artificial Methods

**Genetic engineering** refers to the deliberate modification of an organism's **genetic information** by directly altering its **nucleic acid genome**. This is accomplished by a precise mechanism known as **[[recombinant DNA technology]]**.

#### Recombinant DNA Technology
The procedure of **recombinant DNA technology** involves several sequential steps:
*   **Treatment with restriction enzyme:** The **[[DNA]]** from the microorganism is extracted and cleaved by enzymes called **[[Restriction Endonuclease#Restriction Endonucleases|restriction endonucleases]]** to produce a mixture of **DNA fragments**.
*   **Isolation:** The band containing the desired **[[Gene|gene]]** is isolated by **DNA extraction** and subjected to *[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]]** in a different gel.
*   **Recombination with a vector:** The isolated **DNA fragment** is annealed with a **vector** using the **DNA ligase enzyme**.
*   **Introduction of the vector into bacteria:** The **vector** is introduced into bacteria usually by **[[transformation]]** (e.g., injecting by **electroporation**) or rarely by a **phage vector** via **[[transduction]]**.
*   **Cloning:** Culturing the bacteria containing the desired **gene** followed by expression of the **gene products** yields a large quantity of the desired **[[Protein|protein]]**.

**Mnemonic for Recombinant DNA Technology Steps:** 
**T**ake **I**nteresting **R**ecombinant **I**deas **C**onstantly
*   **T**reatment (with restriction enzymes)
*   **I**solation
*   **R**ecombination
*   **I**ntroduction (into host)
*   **C**loning

> [!warning] Diagram Alert
> Flowchart detailing the sequential steps of Recombinant DNA Technology, from DNA extraction and restriction enzyme cleavage to final Gene Cloning

#### Vectors in Genetic Engineering
A **vector** is a small piece of **DNA** into which a foreign **DNA fragment** can be inserted for **cloning purposes**. It can be stably maintained in an organism to carry the desired genetic material.
*   **[[Recombinant DNA technology and polymerase chain reaction|Plasmids]]** act as essential vectors due to their ability to transfer **DNA** from one cell to another.
*   **[[Bacteriophages]]** and other genetically modified non-pathogenic **viral agents** are also widely used for transfection.

#### Applications of Artificial Gene Transfer
*   **Protein Production:** **Recombinant DNA technology** is utilized for the large-scale production of specific **proteins** such as **vaccines**, **[[insulin]]**, **[[interferons]]**, and **interleukin-2**.
*   **Transgenic Animals:** A foreign **DNA** can be artificially introduced into the **genome** of animals through a process called **transfection**. These **genetically modified organisms** (e.g., **transgenic mice**) are used for a variety of biotechnological applications.
*   **Gene Therapy:** Genetic diseases can potentially be cured by replacing the defective **gene** with a normal **gene** introduced into the patient.

#### Types of Gene Therapy
| Feature | **Ex vivo gene therapy** | **In vivo gene therapy** |
| :--- | :--- | :--- |
| **Process** | **Tissues** removed from the patient are incubated with genetically modified **viruses** to transfect them with the normal **gene**. | Naked **DNA** or a **virus vector** is directly introduced into the patient's **tissues**. |
| **Vectors used** | **Retroviruses** or **adenoviruses**. | **Viral vectors** or naked **DNA**. |
| **Re-introduction** | The transfected **cells** are reintroduced into the patient via **[[transfusion]]**. | Not applicable (direct introduction). |

#### Molecular Tools Facilitating Gene Transfer and Analysis
**Polymerase Chain Reaction** (**[[PCR]]**)
**PCR** is an in vitro **DNA amplification system** that produces millions of copies from small amounts of starting material. It involves three basic steps:
1.  **Denaturation:** Double-stranded **DNA** is dissociated into single-stranded **DNA** at 94Â°C-95Â°C.
2.  **Primer Annealing:** Temperature is reduced to 50Â°C-60Â°C, allowing **oligonucleotide primers** to attach to the target **DNA**.
3.  **Extension:** A heat-stable enzyme (e.g., **Taq polymerase**) extends the primer by adding new **nucleotides** at 72Â°C.

**DNA Probes**
**DNA probes** are radiolabeled or chromogenically labeled pieces of single-stranded **DNA** used to detect homologous **DNA sequences** by **hybridization**.

**[[Blotting Techniques]]**
Techniques used to identify specific **DNA fragments** (e.g., **Southern blotting**) by utilizing **DNA-DNA hybridization** after separating the fragments via **gel electrophoresis**.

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
