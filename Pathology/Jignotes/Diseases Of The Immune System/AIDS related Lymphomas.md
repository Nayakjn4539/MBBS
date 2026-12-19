---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 193
---

# AIDS related Lymphomas

### AIDS-Related Lymphomas

AIDS-related lymphomas are a group of highly aggressive malignancies that occur at a markedly increased rate in individuals infected with the [[Human immunodeficiency virus]] (HIV). The development of a [[lymphoma]] in an HIV-positive patient is considered an AIDS-defining condition. Approximately 5% of patients with [[AIDS]] present with a lymphoma, and another 5% develop it during the course of their disease. Virtually all of these tumors originate from transformed [[B cells]] and fall under the category of [[Non-Hodgkin lymphoma]] (NHL).

#### Pathogenesis and Molecular Basis
The pathogenesis of AIDS-related B-cell lymphomas is multifactorial, involving a complex interplay between chronic immune stimulation, loss of T-cell immunity, and infection by oncogenic viruses. 

*   **Polyclonal B-Cell Activation:** Early in [[HIV  AIDS\|HIV infection]], there is a profound germinal center B-cell hyperplasia. This is driven by [[Cytokines|cytokines]] and a dysregulated immune response. 
*   **Genetic Alterations:** Within the hyperplastic germinal centers, B cells undergo class switching and somatic hypermutation. These processes introduce breaks in [[DNA]] and are inherently error-prone, significantly increasing the risk of acquiring critical chromosomal translocations (e.g., translocation of the MYC oncogene into immunoglobulin gene loci).
*   **Loss of Immune Surveillance:** As HIV progresses and the CD4+ T-cell count declines, the host loses the ability to mount an effective cytotoxic T-cell response against virally infected cells.
*   **Role of Oncogenic Viruses:** 
    *   **[[Epstein-Barr virus]] (EBV):** Strongly implicated in lymphomagenesis, particularly in the setting of severe [[immunosuppression]].
    *   **Human herpesvirus 8 (HHV-8):** Also known as Kaposi sarcoma-associated herpesvirus (KSHV), it drives the formation of rare body cavity lymphomas.

> [!warning] Diagram Alert
> Pathogenesis of B-cell lymphomas in HIV infection highlighting the transition from polyclonal B-cell activation to monoclonal proliferation and the role of EBV and HHV-8

#### Major Types of AIDS-Related Lymphomas

**1. Systemic Lymphomas**
These are the most common lymphomas in HIV-infected individuals and can occasionally arise even in patients with relatively preserved CD4+ T-cell counts.
*   **[[Burkitt lymphoma]]:** An aggressive, fast-growing tumor driven by the overexpression of the MYC protein due to translocations on chromosome 8. It typically presents with extranodal masses, frequently involving the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (abdomen/ileocecum) or bone marrow. Histologically, it exhibits a characteristic "starry-sky" appearance.
*   **[[Diffuse large B-cell lymphoma]] (DLBCL):** Includes immunoblastic and centroblastic variants. This is a highly aggressive malignancy that frequently involves extranodal sites. 

**2. Primary CNS Lymphoma**
*   This tumor arises primarily in the [[central nervous system]] without systemic involvement at the time of diagnosis.
*   It typically occurs in the late stages of HIV infection when patients are profoundly immunosuppressed (CD4+ count usually < 50 cells/µL).
*   **Viral Association:** It is universally (100%) associated with Epstein-Barr virus (EBV) infection of the neoplastic B cells. 

**3. Primary Effusion Lymphoma (PEL)**
*   A rare, unique B-cell lymphoma that presents as malignant effusions in body cavities (e.g., pleural cavity, pericardial cavity, or peritoneal cavity) without a solid tumor mass.
*   **Viral Association:** The tumor cells are characteristically coinfected by both EBV and HHV-8, representing an unusual molecular cooperativity between two oncogenic viruses.

**4. Plasmablastic Lymphoma of the Oral Cavity Type**
*   Occurs primarily in the jaw and oral cavity of HIV-positive patients. 
*   The neoplastic cells display monomorphic plasmablastic morphology and express plasma cell markers (e.g., CD38, CD138) while lacking characteristic B-cell markers (e.g., CD20).

#### Clinicopathological Features

| Lymphoma Subtype | Pathological Features | Viral Association | Key Clinical Setting |
| :--- | :--- | :--- | :--- |
| **Burkitt Lymphoma** | Medium-sized B cells, prominent lipid vacuoles, "starry-sky" pattern, high mitotic rate (Ki-67 ~100%). | ~30-40% associated with EBV. | Can occur with relatively preserved CD4+ counts; often abdominal masses. |
| **Diffuse Large B-Cell Lymphoma** | Large pleomorphic B cells; immunoblastic or centroblastic morphology. | Frequently EBV-associated. | Widespread extranodal involvement. |
| **[[Primary CNS Lymphoma]]** | Atypical lymphoid infiltrates restricted to the brain/meninges. | 100% associated with EBV. | Profound immunosuppression (late-stage AIDS). |
| **Primary Effusion Lymphoma** | Neoplastic cells within serous fluid; no distinct solid mass. | 100% associated with HHV-8; frequently coinfected with EBV. | Pleural, pericardial, or peritoneal effusions. |

#### Easy Memorization Mnemonic
To easily recall the major types of AIDS-related B-cell lymphomas, remember **B-C-E-D**:
*   **B** - **Burkitt lymphoma** (Systemic, MYC translocation)
*   **C** - **CNS lymphoma** (100% EBV, profound immunosuppression)
*   **E** - **Effusion lymphoma** (Primary effusion, HHV-8 + EBV)
*   **D** - **Diffuse large B-cell lymphoma** (Aggressive, extranodal)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
