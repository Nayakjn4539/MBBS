---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 187
---
### Techniques to Detect Viral Growth in Cell Cultures

Viruses are obligate intracellular parasites and require living host cells (such as cell lines) for cultivation. Since viruses are too small to be seen with a standard light microscope, their growth in cell cultures must be identified through various indirect or direct specialized techniques. 

***Mnemonic to remember the techniques: CHIME-V***
*   **C** - **C**ytopathic Effect (CPE)
*   **H** - **H**emadsorption
*   **I** - **I**nterference & **I**mmunological methods
*   **M** - **M**olecular methods
*   **E** - **E**lectron Microscopy
*   **V** - **V**iral antigens & enzymes

---

#### 1. Cytopathic Effect (CPE)
Many viruses cause characteristic morphological changes in the host cells upon replication, collectively known as the Cytopathic Effect (CPE). The specific type of CPE is often unique to a particular virus, aiding in its presumptive identification. 

| **Virus** | **Characteristic Cytopathic Effect** |
| :--- | :--- |
| **[[Enteroviruses]]** (e.g., [[Poliovirus]]) | Crenation and rapid degeneration of the entire cell sheet |
| **[[Measles virus]]**, **[[Respiratory Syncytial Virus]] (RSV)** | Syncytium formation (multinucleated giant cells) |
| **[[Herpes Simplex Virus]] (HSV)** | Diffuse rounding and ballooning of infected cells |
| **[[Adenovirus]]** | Rounding and grape-like clustering of swollen cells |
| **[[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV)** | Cell enlargement, multinucleated giant cells, and characteristic Owl's eye inclusions |

#### 2. Hemadsorption
Certain viruses (e.g., Orthomyxoviruses and Paramyxoviruses) insert viral hemagglutinin glycoprotein spikes into the host cell membrane during replication. 
*   When erythrocytes (e.g., guinea pig or fowl RBCs) are added to the culture, they strongly bind (adsorb) to the surface of the infected cells.
*   *Examples:* [[Influenza virus]], [[Parainfluenza virus]], and [[Mumps virus]].

#### 3. Viral Interference
Some viruses do not produce a visible CPE. The growth of a non-cytopathic virus can be detected by challenging the same cell line with a known cytopathic virus. The first virus "interferes" with the replication of the second virus, preventing the expected CPE.
*   *Example:* [[Rubella virus]] (non-CPE producing) can be grown in a monkey kidney cell line. Its presence is confirmed by adding Echovirus (CPE producing). The expected Echovirus CPE will be absent due to viral interference.

#### 4. Immunological Methods
Immunological techniques use specific antibodies to detect the presence of viral antigens directly on or inside the cultured cells.
*   **Direct Immunofluorescence Assay (DFA):** Infected cells are mounted on a slide, stained with specific antibodies tagged with a fluorescent dye, and viewed under a fluorescent microscope. 
    *   *Special Application:* **Shell vial technique** utilizes low-speed centrifugation of the culture to enhance viral entry and replication, followed by early antigen detection using DFA (highly useful for early detection of Cytomegalovirus).
*   **Immunoperoxidase Staining:** Cells are coated with antibodies tagged with horseradish peroxidase. The addition of a substrate generates a visible color complex that can be observed under a standard light microscope.

#### 5. [[Newer Diagnostic Methods of Parasites#Molecular Methods|Molecular Methods]]
Highly sensitive and specific techniques used to detect viral genes or genomes within the cell culture.
*   **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR):** Amplifies specific DNA segments.
*   **Reverse Transcriptase PCR (RT-PCR):** Used to detect the genome of RNA viruses.
*   **Nucleic Acid Probes:** Utilized for identifying specific nucleotide sequences through hybridization.

#### 6. Electron Microscopy (EM)
Viruses can be directly demonstrated in infected cell lines by observing their characteristic shape and size under an electron microscope.
*   *Examples based on morphology:* Bullet-shaped ([[Rabies virus]]), Wheel-shaped ([[Acute Diarrhoeal Diseases|Rotavirus]]), Space-vehicle shaped (Adenovirus).

#### 7. Detection of Viral Antigens and Viral Enzymes
Viral growth can be confirmed by assaying the culture medium (supernatant) for the release of specific viral markers.
*   **Enzyme Detection:** Demonstrating the presence of the [[Reverse Transcriptase]] enzyme in the culture supernatant indicates the growth of a retrovirus.
*   **Antigen Detection:** Measuring the release of specific viral antigens, such as the p24 antigen in the cultivation of [[Human Immunodeficiency Virus]] (HIV).

> [!warning] Diagram Alert
> Flowchart summarizing the different techniques used to detect viral growth in cell cultures, branching from the central node "Techniques for Viral Detection" into Cytopathic Effect, Hemadsorption, Interference, Immunological Methods, Molecular Methods, Electron Microscopy, and Antigen/Enzyme Detection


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
