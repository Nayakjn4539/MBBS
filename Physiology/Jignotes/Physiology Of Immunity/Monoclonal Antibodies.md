---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 508
---

# Monoclonal Antibodies

Monoclonal antibodies are highly specific [[immunoglobulins]] that are generated from a single specialized clone of [[B lymphocytes]]. Unlike normal [[polyclonal antibodies]] which represent a mixture of different antibodies targeting various parts of an [[antigen]], a monoclonal antibody binds uniquely and specifically to a single antigenic determinant.

#### Production of Monoclonal Antibodies (Hybridoma Technology)
The principle for the production of monoclonal antibodies was discovered by the scientists Niels K Jerne, Georges JF Köhler, and César Milstein, who jointly received the Nobel Prize in Physiology or Medicine in 1984.

The physiological and laboratory steps to produce them involve the creation of a hybridoma:
1.  **Isolation of Target Cells:** An antibody producing cell (typically a spleen cell or stimulated B lymphocyte) is isolated after exposure to a specific antigen.
2.  **Cell Fusion:** The antibody producing cell is fused with a myeloma cell. Myeloma cells are obtained from a B lymphocyte tumor in a patient suffering from [[multiple myeloma]]. 
3.  **Formation of Hybridoma:** The fusion of these two cells results in a hybridoma cell. This hybridoma inherits the immortality and rapid growth characteristics of the tumor cells and the specific antibody-producing capability of the B lymphocytes.
4.  **Cloning:** The fused hybridoma cells are separated, and each single cell is allowed to multiply to form a specific clone of cells. 
5.  **Harvesting:** The single clone of hybridoma cells grows into an antibody-producing tumor that continuously secretes a highly specific monoclonal antibody consisting of the targeted heavy and light chains.

> [!warning] Diagram Alert
> A flowchart illustrating the steps of Hybridoma Technology showing the fusion of a B lymphocyte and a myeloma cell to form a hybridoma and the subsequent cloning to produce monoclonal antibodies

#### Clinical Uses and Applications
Monoclonal antibodies have revolutionized targeted medical therapy and diagnostics due to their immense specificity. 

| Category | Specific Clinical Application |
| :--- | :--- |
| **Diagnostics** | Diagnosis of allergic diseases, hepatitis, and [[sexually transmitted diseases]]. |
| **Oncology** | Detection of [[Molecualr Basis of Cancer\|cancer]] in the early stages. |
| **Therapeutics** | Targeted treatment and management of [[autoimmune diseases]]. |
| **Transplantation** | Prevention of [[transplant rejection]] (graft vs. host responses). |
| **Pharmacology** | Precise measurement of the drug level in a patient’s blood. |
| **Immunization** | Preparation of highly specific vaccines. |

#### Mnemonic for Uses
To easily remember the major clinical applications of monoclonal antibodies, use the mnemonic **MAD CAP**:
*   **M**easurement (of drug level in blood)
*   **A**utoimmune diseases (treatment)
*   **D**iagnosis (of hepatitis, allergic diseases, STDs)
*   **C**ancer (early detection)
*   **A**llograft / Transplant (prevention of transplant rejection)
*   **P**reparation (of vaccines)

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
