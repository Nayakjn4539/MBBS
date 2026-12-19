---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 139
---

# Natural Killer Cells

### Overview of Natural Killer (NK) Cells

Natural Killer cells (NK cells) are a specialized subpopulation of circulating lymphocytes that play a critical role in the [[Natural Killer Cells|innate immune system]]. They are uniquely equipped to recognize and destroy severely stressed, abnormal, or infected cells without prior sensitization. 

#### Origin and Distribution
*   **Lineage:** Derived from the common lymphoid progenitor cell in the bone marrow.
*   **Prevalence:** Constitute approximately 5% to 15% of the total peripheral blood lymphocytes.
*   **Key Characteristic:** Unlike B and T cells, NK cells do not require a specific antigen-antibody interaction or prior immune sensitization to mount an attack, and their killing mechanism is MHC unrestricted.

### Morphologic Features

Microscopically, Natural Killer cells are distinct from the typical small lymphocytes of the adaptive immune system:
*   **Size:** They are non-phagocytic cells that are slightly larger than typical small lymphocytes.
*   **Cytoplasm:** Characterized as large granular lymphocytes because their cytoplasm contains numerous azurophilic granules which house cytotoxic enzymes.

### Immunophenotype and Surface Markers

NK cells do not express the traditional T-cell receptors (TCR) or B-cell receptors (BCR). Instead, they are identified by specific cluster of differentiation (CD) markers.

| Marker | Description and Function |
| :--- | :--- |
| **CD16** | Acts as an Fc receptor for IgG. It binds to the Fc portion of IgG antibodies coating target cells, facilitating antibody-dependent cellular cytotoxicity (ADCC). |
| **CD56** | A surface receptor for neural cell adhesion molecule-1 (NCAM-1), universally used as an identification marker for NK cells. |
| **CD2** | A surface marker present on many NK cells, though more traditionally associated with T cells. |

*Mnemonic to remember NK cell markers:*
Think "**C**rucial **D**efenders **16** to **56**" – NK cells express **CD16** and **CD56** to defend the body.

### Mechanisms of Target Cell Recognition and Killing

The ability of an NK cell to lyse a target cell is governed by a delicate balance of signals received through two main types of surface receptors:

#### 1. Activating and Inhibitory Receptors
*   **Activating Receptors:** These receptors recognize specific surface molecules (ligands) that are induced on host cells during periods of severe cellular stress, such as viral infections or DNA damage (neoplastic transformation).
*   **Inhibitory Receptors:** These receptors constantly scan for the presence of self MHC class I molecules, which are expressed on all healthy, normal nucleated cells. 

> [!warning] Diagram Alert
> mechanism of natural killer cell activation via activating and inhibitory receptors

#### 2. "The Missing Self" Hypothesis
*   **Healthy Cells:** Express high levels of normal MHC class I molecules. When the NK cell's inhibitory receptor binds to these MHC molecules, it sends a strong inhibitory signal that overrides any activating signals, preventing the NK cell from attacking normal host tissues.
*   **Infected or Neoplastic Cells:** Viruses (e.g., [[cytomegalovirus]]) and tumor cells frequently downregulate or lose the expression of MHC class I molecules to evade detection by cytotoxic T lymphocytes. Simultaneously, they upregulate stress-induced ligands. 
*   **The Result:** The NK cell detects the "missing self" (lack of MHC class I inhibitory signal) alongside the presence of stress ligands. This tilts the balance toward activation, causing the NK cell to release its cytotoxic granules and kill the abnormal cell.

#### 3. Antibody-Dependent Cellular Cytotoxicity (ADCC)
NK cells are primary effector cells in Type II hypersensitivity reactions. 
*   When the immune system generates IgG antibodies against a target (like an infected cell or a tumor cell), the antibodies coat the target.
*   The **CD16** receptor on the NK cell recognizes and binds to the Fc tail of these IgG antibodies.
*   This cross-linking powerfully activates the NK cell to secrete lytic enzymes, destroying the IgG-coated target.

### Major Functions
1.  **Antiviral Defense:** They provide rapid, early defense against many viral infections by destroying the infected host cells before the virus can replicate fully.
2.  **Tumor Surveillance:** They identify and eliminate neoplastic cells that have down-regulated MHC Class I molecules to escape the adaptive immune system.

### Clinical Correlations and Pathologies

| Clinical Condition | Pathological Impact on NK Cells |
| :--- | :--- |
| **Chediak-Higashi syndrome** | An autosomal recessive condition characterized by a severe functional defect in phagolysosome fusion. Patients exhibit a marked hyporesponsiveness of NK cells, leading to extreme susceptibility to infections. |
| **Viral Infections & Cancer** | Viruses and [[Tumors of Nasal Cavity#Malignant Tumors\|malignant tumors]] constantly attempt to evade NK cell-mediated lysis. While many viruses suppress MHC I (triggering NK cells), some evolve to express decoy MHC-like molecules that inappropriately engage the NK cell's inhibitory receptors, allowing the infected cells to escape immune detection. |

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
