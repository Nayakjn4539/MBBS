---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 483
---

# Mendelian Susceptibility to Mycobacterial Diseases

### Mendelian Susceptibility to Mycobacterial Diseases (MSMD)

**Definition and Classification**
Mendelian susceptibility to mycobacterial disease (MSMD) comprises a heterogeneous group of monogenic disorders characterized by a primary immunodeficiency. Under the 2022 IUIS classification, it is categorized broadly under defects in intrinsic and innate immunity.

**Pathogenesis and Genetics**
*   The core pathophysiological defect lies within the interferon gamma/interleukin-12 axis (IFN-γ/IL-12 axis). This pathway is crucial for the communication between [[macrophages]] and [[T lymphocytes]], and a defect here severely impairs the body's ability to mount an effective cellular immune response against certain intracellular pathogens.
*   Currently, 18 distinct genetic defects have been identified that result in the MSMD phenotype. 
*   **Phenocopies:** An acquired form of the disease known as adult-onset MSMD can occur secondary to the development of autoantibodies against IFN-gamma.

> [!warning] Diagram Alert
> flowchart showing the interaction between macrophages and t cells via the il-12 and ifn-gamma axis and points of genetic defects in msmd

**Clinical Manifestations**
The name MSMD is somewhat of a misnomer, as affected patients are highly susceptible to several organisms far beyond just mycobacteria. Patients can present at any age with severe, recurrent, or disseminated infections. 

*   **Mycobacterial Infections:**
    *   Unusual susceptibility to weakly virulent environmental mycobacteria (atypical mycobacteria).
    *   Disseminated infection following administration of BCG vaccine strains.
    *   Severe infections with *[[Mycobacterium tuberculosis]]*.
    *   Infections Of Bone caused by atypical mycobacteria.
*   **Other Intramacrophagic Bacteria:** Increased risk for infections with non-typhoidal *[[Enteric Fever|Salmonella]]* (leading to recurrent salmonellosis) and *Listeria*.
*   **Other Pathogens:** Increased susceptibility to certain fungi (e.g., *Cryptococcus*) and various viruses.

*Mnemonic to remember the common pathogens in MSMD:*
**M-S-M-D**
**M** - **Mycobacteria** (BCG, atypical, *M. tuberculosis*)
**S** - **Salmonella** (non-typhoidal)
**M** - **Macrophage-dwelling organisms** (*Listeria*, fungi like *Cryptococcus*)
**D** - **Disseminated infections**

**Diagnosis and Evaluation**
Children and adults presenting with a history of disseminated BCG infection or severe infections with [[atypical mycobacteria]] should undergo prompt evaluation for MSMD.
*   **Flow Cytometry:** IL-12/23-IFN-g pathway flow based studies are the primary screening tools used to identify functional defects in the signaling axis.
*   **Functional Assays:** Used to demonstrate defective cellular responses to IL-12 or IFN-γ stimulation.
*   **Molecular Confirmation:** Definitive diagnosis requires genetic sequencing (such as next generation sequencing, targeted panels, or whole exome sequencing) to pinpoint the exact gene mutation.

**Management Principles**
*   **Antimicrobial Therapy:** Prolonged and aggressive administration of appropriate antibiotics, antifungals, or antivirals depending on the isolated pathogen. Long-term prophylactic therapy with antimicrobials is usually required while awaiting definitive treatment.
*   **Immunomodulation:** Some patients may benefit from subcutaneous Interferon-gamma injections to bypass the defect, provided their IFN-γ receptors are intact. 
*   **Curative Therapy:** [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT) is considered the treatment of choice for severe cellular immunodeficiencies and may be indicated in severe forms of MSMD to replace the defective immune cells.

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
