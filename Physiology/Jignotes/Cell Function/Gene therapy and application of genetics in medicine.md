---
status: pending
tags: []
subject: Physiology
topic: Cell Function
up: 39
---

# Gene therapy and application of genetics in medicine


The application of medical genetics involves using the science of heredity to understand the heritable basis of diseases and to improve the management of these conditions through targeted genetic interventions. 

### Recombinant DNA Technology

Recombinant DNA technology (also known as genetic engineering) is the process of transferring a DNA fragment of interest from one organism into a self-replicating genetic element, such as a bacterial plasmid. This involves cutting, modifying, and joining DNA molecules using specific enzymes.

> [!warning] Diagram Alert
> stages of recombinant dna technology showing gene isolation vector integration and bacterial cloning

**Mnemonic to remember the 4 Stages of Recombinant DNA Technology:**
**C**ats **J**ump **I**nto **C**ars
*   **C**reation
*   **J**oining
*   **I**ntroduction
*   **C**loning

| Stage | Process Name | Description | Key Components/Enzymes |
| :--- | :--- | :--- | :--- |
| **Stage 1** | **Creation** | Making a copy of the essential gene required for the purpose. | mRNA, artificial synthesis, or restriction enzymes (to chop DNA). |
| **Stage 2** | **Joining** | Attaching the generated gene to a vector molecule for cloning. | [[Recombinant DNA technology and polymerase chain reaction\|Plasmids]], [[bacteriophages]], cosmids, DNA ligase. |
| **Stage 3** | **Introduction** | Introducing the vector DNA into the host cell to produce [[chimeric DNA]] (recombinant DNA). | Host cell, chimeric DNA. |
| **Stage 4** | **Cloning** | The chimeric DNA multiplies within the bacterial cells via a process called transfection, yielding a large number of identical target cloned DNA molecules. | Transfection process, target cloned DNA molecules. |

---

### [[Gene therapy and application of genetics in medicine|Gene Therapy]]

Gene therapy involves the direct intervention and alteration of a patient's genetic material to treat or cure a genetic disorder. A primary method used is **gene augmentation**, which is the insertion of a foreign DNA into the genome of a cell to rectify a specific genetic defect.

#### Somatic Cell Therapy
In humans, somatic cell therapy uses nongametic cells. Because these cells are not involved in reproduction, the genetic changes introduced cannot be inherited by future offspring. 

**Steps of Somatic Cell Therapy:**
1.  **Isolation:** Cells containing the defective gene are isolated from the patient and grown in a cell culture.
2.  **Transfection:** The cultured cells are transfected with a remedial gene construct.
3.  **Transfusion:** The successfully transfected cells are then transfused back into the patient to restore normal function.

> [!warning] Diagram Alert
> process of ex vivo somatic cell gene therapy showing cell isolation transfection with remedial gene and transfusion back into the patient

#### Clinical Applications of Gene Therapy

*   **Severe Combined Immunodeficiency Syndrome (SCID):** Gene therapy is used to treat infants lacking the enzyme adenosine deaminase (ADA). Without this enzyme, the child develops SCID and is at risk of dying from severe infections in early childhood.
*   **[[Cystic Fibrosis]]:** Somatic cell therapy is heavily utilized in targeting the genetic defects associated with cystic fibrosis within the lungs.
*   **Cancer:** Gene therapy is a highly useful tool in oncology. A common approach involves inactivating an oncogenic gene by introducing a tumor suppressor gene, which selectively kills the [[Molecualr Basis of Cancer|cancer cells]].

---

### Other Diagnostic and Genetic Tools in Medicine

Beyond therapeutics, applied genetics plays a massive role in the diagnosis and screening of physiological anomalies. 

*   **Karyotyping:** A technique used to identify and map out chromosomes to study their morphology and number. 
    *   **Procedure:** Actively dividing cells (preferably [[lymphocytes]]) are arrested in the metaphase stage using colchicine. They are then spread on a glass slide and stained with Giemsa stain.
    *   **Application:** Identifying specific chromosomal abnormalities (e.g., [[Down Syndrome|Down's syndrome]], Klinefelter's syndrome, Turner's syndrome) that correlate with specific diseases.
*   **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR):** Used for rapid gene amplification, creating millions of copies of a specific DNA segment for detailed study.
*   **[[Blotting techniques]]:** Essential laboratory tools used for [[Genetic Counseling and Screening#Genetic Screening|genetic screening]] and the isolation of specific DNA, RNA, or protein fragments.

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
