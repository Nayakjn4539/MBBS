---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 780
---

# Vector in Gene Therapy

### Definition of Vectors in Gene Therapy
In the context of gene therapy, a vector acts as a molecular delivery truck or carrier molecule designed to deliver a therapeutic gene into the target cells of a patient. Because bare [[DNA]] does not easily enter cells or integrate into the host genome, these specialized vehicles are necessary to achieve successful gene transfer and restore normal cellular function.

> [!warning] Diagram Alert
> flowchart showing classification of gene transfer vectors into viral and non viral types

### Classification of Gene Transfer Vectors
Gene therapy vectors are broadly classified into two major categories:
1. **Viral Vectors**
2. **Non-viral Vectors** (Chemical and Physical methods)

---

### 1. Viral Vectors
Viruses have naturally evolved to encapsulate their genetic material and deliver it efficiently into human cells. In gene therapy, scientists genetically manipulate these viruses by removing their disease-causing genes (rendering them replication-deficient) and inserting the desired therapeutic human gene.

#### A. Retroviruses
*   **Mechanism:** These are RNA viruses that replicate through a DNA intermediate using the enzyme [[reverse transcriptase]]. They integrate their genetic material directly into the [[chromosomes]] of the host cells.
*   **Example:** Moloney murine leukemia virus (MMLV). The *gag*, *pol*, and *env* genes are deleted to make it incapable of replication inside the human body.
*   **Targeting:** First-generation retroviruses can only transduce dividing cells. 
*   **Clinical use:** Successfully used in treating [[severe combined immunodeficiency]] (SCID) caused by [[adenosine deaminase deficiency]] (ADA).

#### B. Lentiviruses
*   **Mechanism:** A specialized subclass of retroviruses (e.g., chimeric Moloney-Human lentiviral vector based on [[HIV  AIDS|HIV]]).
*   **Advantage:** Unlike standard retroviruses, lentiviruses are capable of transducing quiescent or non-dividing cells, such as neurons in the brain.

#### C. Adenoviruses
*   **Mechanism:** A class of double-stranded DNA viruses (normally causing the common cold, respiratory, or eye infections).
*   **Advantage:** Highly efficient at transducing non-dividing cells and can be produced in high titers. 
*   **Disadvantage:** They do not integrate into the host genome (expression wears off within weeks) and elicit a strong immune response and [[Termination of Acute Inflammatory Response|inflammatory response]] in the patient.

#### D. Adeno-associated viruses (AAV)
*   **Mechanism:** Small, single-stranded DNA viruses that can insert genetic material at a specific site on chromosome 19.
*   **Advantage:** All viral genes are removed, making them extremely safe with no known associated disease. They trigger minimal immune response and provide stable, long-term expression. They effectively transduce the brain, skeletal muscle, and liver.
*   **Disadvantage:** Their small genome severely limits the size of the foreign DNA that can be packaged. Production is also labor-intensive.
*   **Clinical use:** Successfully utilized in therapies for Leber congenital amaurosis (retinal dystrophy) and [[hemophilia]].

#### E. Herpes Simplex Viruses (HSV)
*   **Mechanism:** A class of double-stranded DNA viruses (e.g., Herpes simplex virus type 1).
*   **Advantage:** They specifically infect a particular cell type: neurons. They are highly useful for delivering genes to the [[central nervous system]].

---

### 2. Non-Viral Vectors
Non-viral delivery systems use chemical or physical methods to bypass the use of viruses. They evoke much less immunogenic response and lack the risk of viral replication or tumorigenic mutations.

#### A. Chemical Methods
*   **[[Liposomes]] (Plasmid Liposome Complex):** Artificial lipid bilayers or spheres with an aqueous core containing the therapeutic DNA. Cationic liposomes spontaneously form complexes with negatively charged plasmid DNA and enter target cells by fusing with the [[plasma membrane]]. They have no limit on the size of the genes delivered but suffer from inefficient gene transfer into the [[nucleus]] and lack of tissue targeting.
*   **DEAE-dextran:** A polycationic carbohydrate polymer that binds to the anionic phosphodiester backbone of DNA. The complex binds to negatively charged cell membrane surfaces.

#### B. Physical Methods
*   **Microinjection:** Direct injection of DNA into the nuclei of target cells using fine glass needles under microscopy.
*   **Electroporation:** Introducing [[nucleic acids]] into cells by exposing them to a rapid pulse of high-voltage current, causing temporary pores to open in the [[cell membrane]].
*   **Gene Gun Method (Biolistics):** Tungsten particles or gold beads are coated with plasmid DNA and accelerated by helium pressure or electrostatic force to penetrate target tissues. It is quick but can cause cellular damage.

---

### Comparison of Gene Transfer Vehicles

| Vector Type | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Retrovirus** | Integration into host DNA; relatively safe; all viral genes removed. | Semi-random integration; requires [[Cell life cycle\|cell division]]; relatively low titer. |
| **[[Adenovirus]]** | Higher titer; efficient transduction of non-dividing cells. | Toxicity; strong immunological response; prior exposure limits efficacy. |
| **Adeno-associated virus** | Safe; stable expression; all viral genes removed; transduces non-dividing cells. | Small genome limits size of foreign DNA; labor-intensive production. |
| **Liposomes (Non-viral)** | Absence of viral components; lack of immune recognition; no limit to gene size. | Inefficient gene transfer; lack of persistence of DNA; lack of tissue targeting. |

---

### Easy to Remember Mnemonic
To easily recall the main viral vectors used in gene therapy, remember: **"Real Angels Always Help Lives"**
*   **R** - Retrovirus
*   **A** - Adenovirus
*   **A** - Adeno-associated virus (AAV)
*   **H** - [[Herpes simplex virus]]
*   **L** - Lentivirus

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
