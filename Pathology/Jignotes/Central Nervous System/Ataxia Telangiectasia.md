---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1060
---

# Ataxia Telangiectasia

**Overview and Definition**
Ataxia Telangiectasia is a rare, autosomal-recessive disorder characterized by a classic triad of abnormal gait (ataxia), vascular malformations (telangiectases), and a severe [[Acquired Immunodeficiency Syndrome|immunodeficiency]] affecting both [[B cells]] and [[T cells]]. 

**Genetics and Pathogenesis**
The core pathophysiology of Ataxia Telangiectasia revolves around genomic instability and defective DNA repair.
*   **Genetic Defect:** The disease is caused by mutations in the ATM gene (Ataxia Telangiectasia Mutated), which is located on Chromosome 11. 
*   **Normal Protein Function:** The normal ATM gene encodes a [[protein kinase]] that acts as a primary cellular sensor for DNA damage, specifically double-strand breaks. 
*   **Mechanisms of Disease:**
    *   **Impaired DNA Repair & Apoptosis:** In a healthy cell, ATM responds to double-strand breaks by phosphorylating and activating p53, which halts the cell cycle to allow for DNA repair or triggers [[apoptosis]] in cells with irreparably damaged DNA. Lack of functional ATM allows cells with damaged DNA to survive and proliferate.
    *   **Defective Receptor Generation:** ATM is crucial for maintaining the stability of DNA double-strand break complexes during V(D)J recombination. Defective DNA repair severely impairs the generation of functional antigen receptors in developing lymphocytes.
    *   **Impaired Isotype Switching:** The underlying DNA recombination abnormalities also lead to defective Ig isotype switching in B cells.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Ataxia Telangiectasia starting from ATM gene mutation on chromosome 11 to defective DNA repair, impaired V(D)J recombination, and resulting clinical manifestations

**Immunological Abnormalities**
The defect in the ATM gene results in combined immunodeficiency of variable severity, compromising both humoral and cellular arms of the immune system.
*   **Humoral Immunity (B-cell defects):** Patients exhibit defective production of isotype-switched antibodies, manifesting most prominently as low levels of [[IgA]] and IgG2.
*   **Cellular Immunity (T-cell defects):** T-cell deficiencies are typically present but are usually less pronounced than the B-cell defects. This is morphologically associated with thymic hypoplasia.

**Clinical Features**
Because the ATM gene is involved in critical basic cellular functions, its mutation causes a multisystem disease.
1.  **Neurologic Deficits:** Progressive neurodegeneration leads to abnormal gait and movement disorders (ataxia).
2.  **Vascular Anomalies:** Patients develop prominent dilated blood vessels (telangiectases) on the skin and mucous membranes.
3.  **Infectious Susceptibility:** Patients suffer from recurrent upper and lower respiratory tract bacterial infections (sinopulmonary infections) primarily driven by the deficiency of mucosal IgA and circulating IgG2.
4.  **Autoimmune Phenomena:** Multiple autoimmune manifestations frequently occur as immune regulation breaks down.
5.  **Neoplastic Risk:** There is a markedly increased incidence of tumors with advancing age due to profound genomic instability. Patients have a significantly elevated risk for developing [[lymphoma]] and acute leukemia.

**Summary of Key Clinicopathological Features**

| Feature | Description |
| :--- | :--- |
| **Inheritance Pattern** | Autosomal-recessive disorder |
| **Genetic Defect** | Mutation of the ATM gene on Chromosome 11 |
| **Pathologic Mechanism** | Inability to repair double-strand breaks, impaired p53 activation, and defective V(D)J recombination |
| **Immune Profile** | Decreased IgA and IgG2, thymic hypoplasia; affects both B cells and T cells |
| **Classic Presentation** | Ataxia, telangiectases, and recurrent sinopulmonary infections |
| **Oncologic Complications**| High risk for lymphoma and acute leukemia due to genomic instability |

**Mnemonic for Ataxia Telangiectasia**
To easily remember the defining characteristics of this disorder, use the mnemonic **ATAXIA**:
*   **A**TM gene mutation on chromosome 11
*   **T**elangiectases (vascular malformations)
*   **A**taxia (abnormal gait/neurodegeneration)
*   **X**-ray sensitivity (extreme susceptibility to radiation due to failure in repairing DNA double-strand breaks)
*   **I**gA and IgG2 deficiency (leading to respiratory infections)
*   **A**cute leukemia and lymphoma (increased cancer risk)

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
