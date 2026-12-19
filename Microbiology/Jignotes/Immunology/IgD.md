---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 345
---

# Immunoglobulin D

### Immunoglobulin D (IgD)

IgD (IgD) is a specialized glycoprotein and one of the five major classes of [[immunoglobulins]] synthesized by plasma cells. While it is found in very low concentrations in the serum, it plays a crucial fundamental role in the adaptive immune response at the cellular level.

#### General Characteristics and Structure
*   **Basic Structure:** IgD exists as a **7S monomer**.
*   **Heavy Chain:** The specific heavy chain present in IgD is the **delta chain** (δ).
*   **Structural Resemblance:** Structurally, it closely resembles the [[IgG]] molecule, featuring two identical heavy chains and two identical light chains (either kappa or lambda).
*   **Subclasses:** There are two recognized subclasses of this [[Antibody]]: **IgD1** and **IgD2**.

> [!warning] Diagram Alert
> Monomeric structure of IgD embedded in the cell membrane of a naive B lymphocyte acting as a surface receptor alongside IgM

#### Physical and Chemical Properties
The specific physiological properties of IgD distinguish it from other circulating Antibody. 

| Property | Description |
| :--- | :--- |
| **Molecular Weight** | 1,80,000 Daltons |
| **Sedimentation Coefficient** | 7S |
| **Serum Concentration** | 3 mg per 100 ml (0.03 mg/mL) |
| **Half-life** | Approximately 3 days |
| **Distribution** | Mostly intravascular distribution |

#### Biological Role and Functions
Unlike IgG or [[IgA]], which primarily protect body fluids and mucosal surfaces, IgD is generally not secreted in large amounts to neutralize circulating pathogens. Its primary functions are linked to the cellular membrane:

1.  **Surface Receptor:** Along with [[IgM]], IgD is primarily found on the surface of unstimulated (naive) [[B lymphocytes]] circulating in the [[blood]]. 
2.  **Antigen Recognition:** It acts as an **antigen recognition receptor** for the cell.
3.  **B-Cell Activation or Suppression:** The combination of cell membrane-bound IgD with its corresponding [[antigen]] leads to specific stimulation of the B lymphocytes. Depending on the context of the binding, this interaction dictates the fate of the B cell, leading to either:
    *   **Activation and Cloning:** Maturing into plasma cells to secrete Antibody.
    *   **Suppression:** Leading to immunological tolerance.

#### Mnemonic for IgD
To easily remember the function of IgD, use the "**3 D's**":
*   **D**elta heavy chain
*   **D**etector at the **D**oor (acts as a surface recognition receptor on the B cell membrane)
*   **D**ictates development (activation/cloning or suppression of the B lymphocytes)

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
