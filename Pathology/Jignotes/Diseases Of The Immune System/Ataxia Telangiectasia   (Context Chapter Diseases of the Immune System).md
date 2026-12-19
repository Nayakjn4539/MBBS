---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 184
---

# Ataxia Telangiectasia   (Context Chapter Diseases of the Immune System)


### Definition and Overview
[[Ataxia telangiectasia]] is a rare, multi-systemic primary immunodeficiency characterized by a classic triad of abnormal gait, vascular malformations, and marked vulnerability to infections and neoplasms. It is inherited as an autosomal-recessive disorder.

### Aetiopathogenesis and Genetics
The fundamental defect in ataxia telangiectasia lies in a failure of cellular DNA repair mechanisms.
*   **Genetic Mutation:** The disease is caused by mutations in the ATM gene (ataxia telangiectasia mutated), which is located on chromosome 11. 
*   **Normal Function:** The normal ATM gene encodes a protein kinase that responds to DNA damage, specifically double-strand breaks. Upon detecting DNA damage, the ATM kinase phosphorylates and activates p53, which triggers cell cycle checkpoints or [[apoptosis]] in cells with damaged DNA.
*   **Pathologic Consequence:** A defect in the ATM gene leads to an inability to repair DNA double-strand breaks, resulting in the accumulation of damaged DNA within the cell.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of Ataxia Telangiectasia: ATM gene mutation on Chromosome 11 -> Failure to activate p53 -> Defective DNA double-strand break repair -> Accumulation of damaged DNA -> Apoptosis of neuronal cells and defective lymphocyte maturation

### Immunological Defects
The immunodeficiency in ataxia telangiectasia affects multiple arms of the immune system, leading to abnormalities of variable severity.
*   **Combined Cell Defect:** Both [[B cells]] and [[T cells]] are affected by the genetic mutation.
*   **Role of ATM in Lymphocyte Maturation:** The ATM kinase is essential for the stability of DNA double-strand break complexes during V(D)J recombination. A lack of functional ATM impairs the proper generation of antigen receptors on lymphocytes.
*   **Humoral Immunity Defects:** Defective DNA repair severely impacts the DNA recombination events required for Ig isotype switching. Consequently, the most prominent humoral defect is a failure to produce isotype-switched antibodies, leading to significantly reduced levels of [[IgA]] and IgG2.
*   **Cellular Immunity Defects:** The T-cell defects are usually less pronounced than B-cell defects but are strongly associated with thymic hypoplasia. 

### Clinical Features
Patients with ataxia telangiectasia typically present with manifestations across several organ systems, progressing with advancing age. 

*   **Neurological:** Development of progressive neurodegenerative symptoms, most notably ataxia (abnormal, uncoordinated gait) and other neurologic deficits.
*   **Vascular:** Presence of telangiectases (dilated blood vessels or vascular malformations) commonly seen in the skin and conjunctiva. 
*   **Infections:** Patients suffer from recurrent sinopulmonary infections (upper and lower respiratory tract bacterial infections) due to low IgA levels and poor mucosal immunity.
*   **Autoimmunity:** The disease predisposes patients to multiple autoimmune phenomena.
*   **Neoplasia:** There is a markedly increased incidence of tumors with advancing age. In particular, defective DNA repair puts patients at a high risk for developing lymphoid malignancies, notably [[lymphoma]].

### Laboratory Diagnosis and Findings

| Parameter | Finding in Ataxia Telangiectasia |
| :--- | :--- |
| **Genetics** | Mutation in ATM gene on chromosome 11 |
| **Immunoglobulins** | Decreased levels of IgA and IgG2 |
| **Cellular profile** | Defects in both B cells and T cells |
| **Thymus** | Thymic hypoplasia |

### Mnemonic for Ataxia Telangiectasia: **A-T-A-X-I-A**

*   **A**utosomal recessive inheritance
*   **T**elangiectases (dilated blood vessels)
*   **A**TM gene mutation on chromosome 11
*   **X**tra risk of cancer (especially lymphoma)
*   **I**mmunodeficiency (Low IgA/IgG2 and recurrent sinopulmonary infections)
*   **A**taxia (abnormal gait and neurologic deficits)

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
