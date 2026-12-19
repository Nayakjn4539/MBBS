---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 783
---

# Transgenic Organisms

### Transgenic Organisms and Transgenesis

Transgenesis refers to the phenomenon of introducing exogenous DNA into the genome of an organism to create and maintain a stable, heritable character. The foreign DNA introduced is known as a transgene, and the resulting organism is termed a transgenic organism or genetically modified organism (GMO). 

These introduced genes are integrated into both the somatic cells and germ cells, ensuring that the new traits are passed on to successive generations. This is a critical component of modern [[recombinant DNA technology]] and serves as a powerful precursor and experimental model for gene therapy.

---

### Methods of Genetic Modification
There are several major strategies used to create transgenic animals:

1. **Direct Injection of Transgene (Pronuclear Injection):**
   * The transgene is directly microinjected into the male pronucleus of a fertilized ovum.
   * Integration of the [[DNA]] is random.
   * Produces variable copy numbers of the transgene and variable expression levels in the founder animals.
   * Primarily used to create **gain-of-function models** (using tissue-specific promoters) or **loss-of-function models** (using antisense transgenes).
2. **Targeted Mutagenesis via Embryonic Stem Cells:**
   * Utilizes homologous recombination within [[Gene Editing|embryonic stem cells]] (ES cells) to replace an endogenous gene with a mutated or modified transgene.
   * Allows for highly specific, targeted integration.
3. **Animal Cloning:**
   * Utilizes somatic cell nuclear transfer and the principle of totipotency (e.g., Dolly the sheep).
4. **Forward Genetics:**
   * Random mutations are created using chemical agents like N-ethyl-N-nitrosourea (ENU), followed by phenotype selection and genetic characterization to identify novel genes.

---

### Targeted Mutagenesis: The "Knock" Terminology
Using homologous recombination in embryonic stem cells, researchers can precisely manipulate mammalian genomes. 

* **Gene Knockout:** The endogenous gene is completely deleted or inactivated (replaced by a mutated, non-functional transgene).
* **Gene Knockin:** A mutated endogenous gene is replaced by a normal transgene to accurately model human diseases or correct a defect.
* **Gene Knockdown:** Gene silencing mediated by [[siRNA]] or miRNA (RNA interference), which suppresses the expression of a deleterious gene without deleting it.
* **Gene Knockup:** The transcription of a specific gene is intentionally increased using targeted [[Cellular Activation#Transcription Factors|transcription factors]].

---

### Generation of a Knockout Mouse
The creation of a knockout mouse is a labor-intensive but highly rewarding process used to define the biological role of a specific gene.

> [!warning] Diagram Alert
> flowchart showing the generation of a knockout mouse from ES cell transfection to the breeding of homozygous chimeric offspring

1. **Inactivation:** A recombinant purified gene is artificially inactivated (often by inserting an antibiotic resistance gene like *neo*).
2. **Culturing:** Embryonic stem cells are cultured from a donor mouse.
3. **Transfection:** The cloned, mutated, non-functional gene is transfected into the cultured embryonic stem cells.
4. **Homologous Recombination:** A small percentage of cells incorporate the non-functional transgene, replacing the normal gene.
5. **Isolation:** The successfully altered embryonic stem cells are selected and isolated.
6. **Microinjection:** The altered cells are microinjected into a mouse [[blastocyst]].
7. **Implantation:** The blastocyst is implanted into the uterus of a pseudo-pregnant foster mother.
8. **Breeding:** The resulting chimeric offspring are bred over several generations to yield mice that are homozygous for the altered gene in all their somatic cells and germ cells.

---

### Animal Bioreactors (Pharm Animals)
Transgenesis is wonderfully utilized to turn animals into factories for the production of scarce and therapeutically important human proteins. These animals are referred to as animal bioreactors or "pharm animals". 

| Transgenic Animal | Protein / Therapeutic Agent Produced |
| :--- | :--- |
| **Transgenic Cow** | Lactoferrin, [[Interferons]] |
| **Transgenic Goat** | Tissue plasminogen activator (tPA), Antithrombin III |
| **Transgenic Mouse** | [[Immunoglobulins]], [[Direct Thrombin Inhibitors\|Urokinase]] |
| **Transgenic Pig** | Human hemoglobin |

---

### Applications of Transgenic Animals in Medicine

**Mnemonic to remember applications: "MODELS"**
* **M**edical Bioreactors (production of scarce pharmaceuticals like tissue plasminogen activator).
* **O**ncology and Disease study (e.g., Oncomouse for cancer research).
* **D**NA regulatory element analysis (studying promoters and enhancers).
* **E**xpression of genes during differentiation and development.
* **L**ineage and physiological effects of specific genes.
* **S**creening for gene therapy protocols.

**Notable Transgenic Mouse Models:**
* **Human mouse:** A transgenic mouse engineered to display a human immune system.
* **Alzheimer's mouse:** Used to understand the pathological basis of [[Alzheimer's disease]] and amyloid plaque formation.
* **Oncomouse:** An animal model carrying specific [[oncogenes]] to study cancer development and tumorigenesis.
* **Prostate mouse:** A model utilized specifically to understand prostate cancer.
* **SCID mouse:** A knockout mouse lacking a functional immune system, highly valuable for transplantation and allergy research.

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
