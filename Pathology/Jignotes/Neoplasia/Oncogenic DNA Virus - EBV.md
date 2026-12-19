---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 241
---

# Oncogenic DNA Virus - EBV

### Oncogenic DNA Virus: Epstein-Barr Virus (EBV)

[[Epstein-Barr virus]] (EBV) is a highly prevalent oncogenic DNA virus belonging to the herpesvirus family. It holds the historical distinction of being the first virus directly linked to a human tumour, specifically [[Burkitt lymphoma]]. EBV is implicated in the pathogenesis of a diverse array of human neoplasms, encompassing various [[Lymphoma|lymphomas]] and carcinomas.

#### Cellular Targets and Receptors
EBV exhibits a strong tropism for specific human cells, establishing a persistent, latent infection:
*   **[[B lymphocytes]]:** The virus attaches to and infects B cells primarily via the CD21 receptor (also known as complement receptor 2 or CR2).
*   **Epithelial cells:** EBV also infects the epithelial cells of the [[oropharynx]].

#### Molecular Pathogenesis of EBV Oncogenesis
Infection by EBV is typically latent, meaning there is no active viral replication and the host cells are not lysed or killed. Instead, the virus integrates its DNA into the host and expresses specific viral proteins that immortalize the infected cells and dysregulate normal cell cycle controls. 

The critical viral oncoproteins include:

*   **Latent Membrane Protein-1 (LMP-1):** 
    *   Functions as a constitutively active CD40 receptor.
    *   Activates the NF-κB pathway and JAK/STAT signaling pathway, which drives autonomous B-cell survival and proliferation.
    *   Actively prevents [[apoptosis]] by upregulating the anti-apoptotic gene BCL2.
*   **Epstein-Barr Nuclear Antigen 2 (EBNA-2):** 
    *   Functions by mimicking a constitutively active Notch receptor.
    *   Transactivates key host genes, including cyclin D and the SRC family proto-oncogenes, actively promoting cell cycle progression.
*   **Viral IL-10 (vIL-10):** 
    *   The EBV genome contains a homologue of host interleukin-10.
    *   This protein suppresses the activation of [[T cells]] by [[macrophages]], contributing to the immune evasion of the EBV-infected cells.

**The Multistep Phenomenon:**
EBV infection initially induces a polyclonal proliferation of B cells. In an immunocompetent individual, this is kept in check by the immune system (often presenting as self-limiting [[infectious mononucleosis]]). However, if the patient is immunosuppressed (e.g., due to [[malaria]] acting as a co-factor), or if the proliferating cells acquire additional genetic hits—such as the characteristic **`t(8;14)`** mutation that activates the MYC oncogene—the cells undergo monoclonal neoplastic transformation.

> [!warning] Diagram Alert
> Flowchart demonstrating EBV attaching to CD21 on B cells, leading to LMP-1 and EBNA-2 activation, causing polyclonal B cell proliferation, and ultimately acquiring the t(8;14) MYC translocation to form monoclonal Burkitt Lymphoma

#### Neoplasms Associated with EBV

The following table summarizes the primary malignancies firmly associated with EBV infection:

| Associated Neoplasm | Key Pathological Features & Clinical Associations |
| :--- | :--- |
| **Burkitt lymphoma** | Primarily the **African endemic form**, which has a >90% to 100% association with EBV. Often presents as a mass in the jaw/mandible and is epidemiologically linked to malaria co-infection. Features a "starry-sky" histological appearance. |
| **[[Nasopharyngeal carcinoma]]** | An anaplastic carcinoma demonstrating a 100% association with EBV. Endemic in Southern China and Arctic Inuit populations. |
| **[[Hodgkin lymphoma]]** | EBV is found in 30% to 40% of all cases. It is most strongly associated with the **mixed cellularity** and **lymphocyte depletion** subtypes of classical Hodgkin lymphoma. |
| **[[Cutaneous B-Cell Lymphomas\|B-cell lymphomas]] (Immunosuppression-related)** | Highly prevalent in immunosuppressed individuals, such as patients with [[HIV  AIDS\|HIV/AIDS]] or those developing post-transplant lymphoproliferative disorder. |
| **Other Malignancies** | Associated with some gastric carcinomas and NK cell lymphomas. |

> **Mnemonic for EBV-associated Tumours:**
> **B**ad **H**erpes **N**ever **G**oes **P**eacefully
> *   **B** = **B**urkitt lymphoma
> *   **H** = **H**odgkin lymphoma
> *   **N** = **N**asopharyngeal carcinoma
> *   **G** = **G**astric carcinoma
> *   **P** = **P**ost-transplant / Immunosuppressed B-cell lymphomas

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
