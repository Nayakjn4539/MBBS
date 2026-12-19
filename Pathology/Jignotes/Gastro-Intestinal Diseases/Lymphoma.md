---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 583
---

# Gastrointestinal Lymphomas

### Overview of Lymphomas in the Gastrointestinal (GI) Tract
Primary lymphomas of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] are almost exclusively Non-Hodgkin Lymphomas (NHLs). The stomach is the most common primary extranodal site for the development of NHLs worldwide. While most lymphomas arise in [[lymph nodes]], a significant percentage arise in the gastrointestinal mucosa due to chronic inflammation or infections.

---

### Classification of Gastrointestinal Lymphomas

#### 1. Extranodal Marginal Zone B-Cell Lymphoma (MALToma)
A low-grade, mature B-cell tumor arising from the Mucosa-Associated Lymphoid Tissue (MALT). It most commonly occurs in the stomach but can also involve the small intestine and large bowel.

*   **Etiopathogenesis**: 
    *   Highly associated with chronic Helicobacter pylori infection in the stomach.
    *   The chronic infection leads to the accumulation of H. pylori-reactive [[T cells]], which continuously stimulate a polyclonal proliferation of [[B lymphocytes]]. Over time, mutations accumulate leading to a monoclonal MALT lymphoma.
*   **Genetics & Molecular Pathology**:
    *   Acquisition of specific chromosomal translocations: **t(11;18)**, **t(14;18)**, or **t(1;14)**. 
    *   These translocations result in the upregulation of BCL10 or MALT1 proteins, which subsequently activate the NF-κB pathway to promote B-cell growth and survival.
*   **Clinical Course & Treatment**:
    *   **Early Stage**: The tumor remains antigen-dependent. Eradication of the bacteria using antibiotic therapy often results in complete regression (cure) of the lymphoma.
    *   **Late Stage**: With further clonal evolution and the acquisition of the above translocations, the tumor becomes antigen-independent (unresponsive to antibiotics) and may transform into a high-grade [[Diffuse Large B-Cell Lymphoma]] (DLBCL).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of gastric MALToma from H. pylori infection to antigen-independent transformation

#### 2. Diffuse Large B-Cell Lymphoma (DLBCL)
This is a high-grade large cell immunoblastic lymphoma and is the most common overall aggressive lymphoma in the gastrointestinal tract.
*   **Pathogenesis**: It can arise *de novo* or represent a progression/transformation from a pre-existing low-grade MALToma. 
*   **Morphology**: Exhibits a diffuse growth pattern of large, pleomorphic [[lymphoid cells]] with prominent nucleoli and high mitotic activity. 

#### 3. Burkitt Lymphoma (Sporadic Type)
A high-grade, very aggressive [[non-Hodgkin lymphoma]] composed of intermediate-sized, small noncleaved [[B cells]].
*   **Clinical Presentation**: Unlike the endemic (African) form that typically affects the jaw, the **sporadic (North American) form** preferentially involves the abdomen, frequently manifesting as a large mass in the bowel (often the ileocecum), retroperitoneum, and [[ovaries]].
*   **Genetics**: Strongly driven by the **t(8;14)** translocation, which fuses the MYC oncogene on chromosome 8 to the IgH gene on chromosome 14, leading to MYC overexpression and rapid cellular proliferation.
*   **Morphology**: High mitotic rate and massive cell death attract numerous macrophages. The presence of these pale, debris-filled [[macrophages]] against a dark background of tightly packed tumor cells creates the classic starry sky appearance.

#### 4. Mantle Cell Lymphoma
*   **Clinical Presentation in the GI tract**: Frequently involves the bowel by forming multiple submucosal nodules that grossly resemble polyps. This unique macroscopic appearance in the gastrointestinal tract is termed lymphomatoid polyposis.
*   **Genetics**: Driven by the **t(11;14)** translocation, causing overexpression of Cyclin D1.

---

### Comparison of Major GI Lymphomas

| Feature | MALToma | Diffuse Large B-Cell Lymphoma | [[Burkitt Lymphoma]] (Sporadic) | [[Mantle Cell Lymphoma]] |
| :--- | :--- | :--- | :--- | :--- |
| **Cell Grade** | Low-grade | High-grade | High-grade | Intermediate/Aggressive |
| **Primary Location** | Stomach (most common) | Stomach, Intestines | Ileocecum, Abdomen | Small bowel, Colon |
| **Key Associations** | [[Helicobacter pylori]] | *De novo* or progressed MALToma | [[Epstein-Barr virus]] (less than endemic) | Generalized lymphadenopathy |
| **Genetics** | t(11;18), t(14;18), t(1;14) | Variable (MYC, BCL2, BCL6) | t(8;14) involving MYC gene | t(11;14) involving Cyclin D1 |
| **Key Morphology** | Lymphoepithelial lesions | Diffuse sheets of large cells | Starry sky appearance | Lymphomatoid polyposis |

---

### Important Clinical Pearls & Mnemonics

> **Mnemonic for Sporadic Burkitt Lymphoma:**
> **S**poradic Burkitt involves the **S**tomach/abdomen (Bowel).
> It shoots for the **STARS** (Starry sky appearance).

> **Mnemonic for MALToma Translocations:**
> **MALT**
> **M**utation **A**t **L**ocus **T**en & Eighteen *(Reminds of t(11;18), the most common genetic hallmark).*

*   *Remember:* If a patient presents with a primary gastric MALToma, the **first line of therapy** is treating the underlying H. pylori infection with antibiotics. 
*   *Progression:* Loss of response to antibiotics signifies progression to an antigen-independent state, often correlating with transformation to DLBCL.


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
