---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 170
---

# Structural Symmetry in Viruses

The arrangement of capsomeres (protein subunits) around the viral [[Nucleic Acids|nucleic acid]] core determines the structural symmetry of a virus. This protein shell, known as the capsid, protects the viral genome and exists in distinct geometric configurations. Based on this arrangement, viruses exhibit three primary types of symmetry: icosahedral symmetry, helical symmetry, and complex symmetry.

> [!warning] Diagram Alert
> geometric structure of an icosahedral virus showing 20 triangular facets and 12 vertices alongside a helical virus structure showing coiled capsomeres

### 1. Icosahedral Symmetry
Also referred to as **cubical symmetry**, this is a highly structured, rigid, and symmetric geometric configuration.

*   **Geometric Structure**: The capsomeres are arranged to form an icosahedron, which features exactly **20 triangular facets** and **12 corners (vertices)**.
*   **Composition**: The capsid consists of several different polypeptides grouped into structural subassemblies. The empty space inside this rigid structure houses the nucleic acid genome.
*   **Appearance**: Due to their structure, viruses smaller than 50 nm with this symmetry may appear spherical when viewed under an [[electron microscope]].
*   **Examples**:
    *   *All* Oncogenic DNA Virus possess icosahedral symmetry, with the sole exception of [[Poxviruses]].
    *   Many RNA viruses also exhibit this symmetry (e.g., Picornaviruses, Togaviruses, Flaviviruses).

> **Mnemonic:** 
> To remember the DNA virus exception: **"Pox is out of the Box!"** 
> (All DNA viruses fit neatly into an icosahedral "box" *except* Poxviruses, which have a complex shape).

### 2. Helical Symmetry
In this configuration, the capsomeres are bound directly to the viral nucleic acid and wound together in a spiral or cylindrical shape.

*   **Geometric Structure**: The capsomeres coil continuously to form a helix or spiral tube surrounding the genome.
*   **Composition**: The capsid is typically constructed from multiple copies of a single polypeptide type, which simplifies the genetic information required for structural components.
*   **Appearance**: These viruses are often flexible and rod-shaped or thread-like.
*   **Envelope Association**: In human pathogens, *all* viruses with helical symmetry are enclosed within a lipid envelope and contain an RNA genome. 
*   **Examples**: Several important RNA viruses feature this symmetry, including:
    *   Myxoviruses (e.g., Influenza viruses)
    *   Rhabdoviruses (e.g., [[Rabies virus]])
    *   Filoviruses (e.g., [[Ebola virus]])
    *   Bunyaviruses

> **Mnemonic:** 
> For medically important enveloped helical viruses: **"My Rabid Filo Bunny"**
> * **My** = Myxoviruses
> * **Rabid** = Rhabdoviruses
> * **Filo** = Filoviruses
> * **Bunny** = Bunyaviruses

### 3. Complex Symmetry
Viruses that do not conform to purely icosahedral or helical patterns are classified as having complex symmetry.

*   **Structure**: They possess an elaborate, irregular architecture that cannot be easily categorized into the other two standard groups.
*   **Examples**: The classic example of this symmetry among medically important viruses are the Poxviruses (such as [[Smallpox|Variola virus]], the causative agent of smallpox).

### Comparison of Icosahedral and Helical Symmetry

| Feature | Icosahedral Symmetry | Helical Symmetry |
| :--- | :--- | :--- |
| **Shape** | Spherical, cubical, or symmetric polyhedral | Rod-shaped, coiled, or spiral |
| **Capsomere Arrangement** | 20 triangular facets and 12 vertices | Wound circularly around the nucleic acid |
| **Rigidity** | Rigid structure | Often flexible |
| **Polypeptide Composition** | Multiple different polypeptides | Multiple copies of a single polypeptide |
| **Genomes Found** | Both DNA viruses and RNA viruses | Found exclusively in enveloped RNA viruses (in humans) |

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
