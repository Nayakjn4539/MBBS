---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 183
---

# Tissue culture - Cell Line

### Preparation of Cell Lines

Tissue culture is the most widely utilized method for virus isolation in the laboratory. While historical methods included organ culture and explant culture, cell line culture is essentially the only method in routine diagnostic use today.

The preparation of cell lines involves the following sequential steps:
1.  **Tissue Digestion**: Tissues are completely digested by treatment with proteolytic enzymes (such as [[trypsin]] or collagenase).
2.  **Mechanical Dissociation**: Mechanical shaking is applied to completely dissociate the tissue components into individual cells.
3.  **Suspension in Growth Medium**: The washed and counted cells are suspended in a viral growth medium. This medium contains a balanced salt solution, [[proteins#Essential Amino Acids|essential amino acids]], [[vitamins]], salts, and [[glucose]]. It is supplemented with 5–10% fetal calf serum and antibiotics. 
4.  **pH Maintenance**: The medium is buffered with bicarbonate to maintain a pH of 7.2–7.4, and phenol red is added as a pH indicator.
5.  **Monolayer Formation**: The cell suspension is dispensed into tissue culture flasks. Upon incubation, the cells adhere to the glass or plastic surface and divide to form a confluent monolayer sheet within a week.

> [!warning] Diagram Alert
> Flowchart showing the stepwise preparation of cell lines from tissue digestion with proteolytic enzymes to the formation of a confluent monolayer in a tissue culture flask

### Classification of Cell Lines

Based on their origin, chromosomal characteristics, and ability to divide, cell lines are classified into three major categories.

**Table 1: Types of Cell Lines and Their Characteristics**

| Type of Cell Line | Origin and Characteristics | Number of Divisions | Examples and Viral Susceptibility |
| :--- | :--- | :--- | :--- |
| **Primary cell lines** | Derived from normal cells of freshly excised animal or human tissue. Contain a normal diploid chromosome number. | Limited growth (5–10 divisions) | - Primary monkey kidney cell line (PMKC): Used for Myxoviruses, [[enteroviruses]].<br>- Human amnion cell line. |
| **Diploid cell strains (Secondary cell lines)** | Contain normal diploid chromosomes. | Up to 50 divisions | - Human embryonic lung cell strain (WI-38, MRC-5): Used for vaccines ([[rabies vaccine]], chickenpox vaccine, MMR vaccine) and isolation of [[Herpes simplex virus]] (HSV), [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV), and [[Varicella-zoster virus]] (VZV).<br>- Human fibroblast cell line: Excellent for recovery of CMV. |
| **[[Continuous cell lines]]** | Derived from [[Molecualr Basis of Cancer\|cancer cells]]. Possess abnormal, haploid, or heteroploid chromosomes. | Indefinite growth (Immortal) | - HeLa cell line (Human cervical cancer): [[Poliovirus]], [[Adenovirus]].<br>- HEp-2 cell line (Human epithelioma of larynx): [[Respiratory syncytial virus]] (RSV), Adenovirus.<br>- Vero cell line (Vervet monkey kidney): [[Rabies virus]], [[Acute Diarrhoeal Diseases\|Rotavirus]], Japanese encephalitis virus. |

### Detection of Viral Growth in Cell Culture

Because viruses are obligate intracellular parasites, their multiplication within the cell line culture must be confirmed by observing specific alterations or properties in the host cells.

#### 1. Cytopathic Effect (CPE)
Some viruses (known as cytopathic viruses) induce characteristic morphological changes in the infected cells, which can be observed under a light microscope. 

**Table 2: Characteristic Cytopathic Effects**

| Type of Cytopathic Effect (CPE) | Associated Virus |
| :--- | :--- |
| Rapid crenation and degeneration of the entire cell sheet | Enteroviruses |
| Syncytium or multinucleated giant cells formation | [[Measles virus]], Respiratory syncytial virus (RSV), Herpes simplex virus (HSV) |
| Diffuse roundening and ballooning of cells | Herpes simplex virus (HSV) |
| Cytoplasmic vacuolations | Simian vacuolating virus-40 (SV 40) |
| Large granular clumps resembling "bunches of grapes" | Adenovirus |

*Mnemonic for Adenovirus CPE:* **A**denovirus bunches like **A**dam's grapes.

#### 2. Viral Interference
The growth of a non-cytopathic virus in cell culture can be detected by subsequently challenging the cell line with a known cytopathic virus. If the primary virus has successfully grown, it will "interfere" and inhibit the expected cytopathic effect of the challenge virus (e.g., isolating [[Rubella virus]] by challenging with an echovirus).

#### 3. Hemadsorption
Cells infected by certain viruses express viral hemagglutinin glycoproteins on their surface membranes. When guinea pig erythrocytes or fowl erythrocytes are added to the culture, they adsorb to the surface of the infected cells. This is extensively used for detecting [[Parainfluenza virus]] and [[Influenza virus]].

#### 4. Immunofluorescence Assay (IFA)
Virus-infected cells are mounted on a slide, stained with specific antibodies tagged with a fluorescent dye, and viewed under a [[fluorescent microscope]] to detect viral antigens on the surface of the cells.

#### 5. Molecular Methods
Viral genes can be rapidly detected directly from the infected cell lines using techniques like [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) or nucleic acid probes.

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
