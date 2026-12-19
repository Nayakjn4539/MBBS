---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 456
---

# Anaplastic Large Cell Lymphoma

### Anaplastic Large Cell Lymphoma (ALCL)

**Anaplastic Large Cell Lymphoma** is a distinct type of **mature T-cell neoplasm** (a subtype of **[[Non-Hodgkin Lymphoma]]** or NHL) that typically presents with lymph node involvement and is characterized by large, pleomorphic lymphoid cells. 

#### Classification
Based on the World Health Organization (WHO) classification, **Anaplastic Large Cell Lymphoma** falls under the peripheral (mature) T-cell and **NK-cell neoplasms**. The two primary variants recognized clinically include:
1. **Primary systemic anaplastic large T-cell lymphoma**
2. **Primary cutaneous anaplastic large T-cell lymphoma**

#### Pathogenesis and Genetics
The development of ALCL is heavily linked to specific genetic alterations, predominantly involving the **ALK gene** (**Anaplastic Lymphoma Kinase gene**) located on **chromosome 2p**. 
*   **Translocation:** The characteristic chromosomal abnormality is **t(2;5)(p23;q35)**. 
*   **Fusion Protein:** This translocation leads to the creation of an **ALK fusion protein**. 
*   **Mechanism:** The presence of the **ALK fusion protein** drives constitutive tyrosine kinase activity, leading to unregulated cell proliferation and tumor survival.

> [!warning] Diagram Alert
> Pathogenesis of ALCL showing the t(2;5) translocation leading to ALK fusion protein and subsequent uncontrolled T-cell proliferation

#### Morphological Features
The microscopic evaluation of ALCL reveals highly characteristic cellular morphology:
*   **Hallmark cells**: These are the classic diagnostic neoplastic cells found in ALCL.
*   **Cytoplasm:** The cells are uniquely large with abundant cytoplasm.
*   **Nuclei:** The nuclei exhibit distinct shapes, classically described as **horseshoe-like nuclei**, **embryoid nuclei**, or **doughnut-shaped nuclei**. 

> [!warning] Diagram Alert
> Histological appearance of Anaplastic Large Cell Lymphoma demonstrating large hallmark cells with horseshoe-shaped/doughnut-shaped nuclei and abundant cytoplasm

#### Immunophenotype (Immunohistochemistry)
Flow cytometry and immunohistochemistry (IHC) are critical for confirming the diagnosis of ALCL. The tumor cells express a specific profile of surface and intracellular markers:

| Marker Category | Specific Markers | Interpretation / Notes |
| :--- | :--- | :--- |
| **Diagnostic Markers** | **CD30** | Strongly positive; classically expressed on the large neoplastic cells. |
| **Genetic/Protein Marker** | **ALK1/2** | Positive; cytoplasmic and nuclear staining specifically correlates with the variant translocations like **t(2;5)(p23;q35)**. |
| **Epithelial Marker** | **Epithelial Membrane Antigen** (**EMA**) | Positive. |
| **T-cell / Activation Markers**| **CD25**, **CD43**, **CD4** (+/-) | Variable T-cell marker expression; CD4 can be positive or negative. |
| **Functional Markers** | **Cytotoxic granules** | Positive; confirms the cytotoxic T-cell lineage. |

> **Mnemonic for ALCL:**
> **A** - **ALK gene** translocation t(2;5)
> **L** - **Large cells** with abundant cytoplasm
> **C** - **CD30** positive
> **L** - Looks like a **horseshoe** (**Hallmark cells** with horseshoe nuclei)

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
