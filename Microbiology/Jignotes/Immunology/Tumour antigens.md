---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 405
---

# Tumour antigens

### Classification of Tumour Antigens
Tumour antigens are specific antigenic molecules expressed on the surface of tumour cells that can trigger an immune response within the host. They are broadly classified into two major categories based on their uniqueness to the tumour cells:
1.  Tumour-specific transplantation antigens (TSTAs)
2.  Tumour-associated transplantation antigens (TATAs)

> [!warning] Diagram Alert
> Classification of Tumour Antigens and their presentation via MHC class I molecules to Cytotoxic T cells

#### 1. Tumour-Specific Transplantation Antigens (TSTAs)
Tumour-specific transplantation antigens are unique antigens present exclusively on tumour cells and are completely absent in the normal, healthy cells of the body. 

*   **Pathogenesis:** They generally result from genetic [[mutations]] within the tumour cells that generate altered cellular [[Protein|proteins]]. Cytosolic processing of these abnormal proteins yields novel peptides.
*   **Antigen Presentation:** These novel peptides are presented on the cell surface along with MHC class I molecules, which specifically induces a cell-mediated immune response mediated by tumour-specific cytotoxic T lymphocytes. 
*   **Inducing Agents:** TSTAs can be induced by chemical, physical, or viral carcinogens.

**Types of TSTAs based on Inducing Agents:**
*   **Chemically or Physically Induced Tumours:** The TSTA produced is highly tumour-specific. Even if multiple tumours are induced by the exact same carcinogen (e.g., methylcholanthrene or [[Radiation Carcinogenesis|ultraviolet light]]), each distinct tumour will possess a uniquely different TSTA.
*   **Virus-Induced Tumours:** The TSTA is virus-specific rather than tumour-specific. All tumours produced by a specific oncogenic virus (e.g., [[Epstein-Barr virus]] or [[Human Papilloma Virus|Human papillomavirus]]) will share the exact same TSTA, regardless of the tissue of origin.

#### 2. Tumour-Associated Transplantation Antigens (TATAs)
Tumour-associated transplantation antigens (TATAs) are not unique to malignant cells; they may also be expressed by normal cells, but usually at extremely low or undetectable levels. In tumour cells, their expression levels become exponentially amplified. 

**Subtypes of TATAs:**
*   **Oncofetal Antigens:** These are proteins normally expressed on host cells only during fetal life and are silenced or absent in normal adults. The reactivation of embryonic genes in the tumour cells causes these antigens to be expressed on fully differentiated malignant cells. 
    *   *Examples:* [[Alpha Fetoprotein|Alpha-fetoprotein]] (AFP) seen in hepatomas, and Carcinoembryonic antigen (CEA) seen in colonic cancers.
*   **Differentiation Antigens:** These are cell lineage-specific antigens that are overexpressed in certain malignancies. 
    *   *Examples:* CD10 (an antigen expressed in early [[B-lymphocytes]]) is heavily present in B-cell leukemias. [[Prostate specific antigen]] (PSA) is highly expressed and used as a diagnostic indicator in [[prostatic cancer]].

### Summary of Common Tumour Markers

| Tumour Marker (TATA) | Antigen Type | Associated Malignancy |
| :--- | :--- | :--- |
| **Alpha-fetoprotein (AFP)** | Oncofetal antigen | [[Hepatocellular carcinoma]] / Hepatoma |
| **Carcinoembryonic antigen (CEA)** | Oncofetal antigen | [[Colorectal cancer]] / Colonic cancers |
| **Prostate specific antigen (PSA)** | Differentiation antigen | Prostate cancer |
| **CD10** | Differentiation antigen | B-cell leukemia |
| **CA 125** | Tumour-associated antigen | [[Ovarian cancer]] (referenced as a marker exception) |

> **Mnemonic for major Tumour-Associated Antigens:** 
> **"PAC"** your bags, the tumour is growing!
> **P** = **P**rostate Specific Antigen (Prostate)
> **A** = **A**lpha-fetoprotein (Liver/Hepatoma)
> **C** = **C**arcinoembryonic Antigen (Colon)

### Immune Response to Tumour Antigens
Both cell-mediated immune response and humoral immune response are demonstrated in malignancy, attempting to limit tumour growth.

*   **Cytotoxic T Cells:** Specifically recognize and attack foreign tumour cells expressing altered peptides via MHC class I molecules.
*   **Delayed-type Hypersensitivity T cells (Td cells):** Play a significant role in tumour killing via the secretion of specific lymphokines.
*   **Natural Killer (NK) Cells:** Provide the first line of defense against many tumours. They can kill tumour cells directly in the absence of an [[Antibody]] and also participate actively in antibody-dependent cellular cytotoxicity (ADCC). 

### Immune Evasion by Tumour Cells
Despite the presence of tumour antigens, malignancies can evade host immune surveillance through several mechanisms:
*   **Downregulation of MHC I:** Many tumour cells express abnormally low levels of MHC class I molecules, effectively preventing their recognition and destruction by cytotoxic T cells.
*   **Masking Tumour Antigens:** Tumours may produce and coat themselves in a host mucoprotein called sialomucin. Since it is a normal body component, the immune system fails to recognize the hidden tumour cells as foreign.
*   **Modulation of Surface Antigens:** Tumour cells may actively shed or cease the expression of their surface antigens, making them immunologically invisible.
*   **Production of Blocking Antibodies:** Some cancers invoke the host's immune system to produce non-lytic blocking antibodies that bind the tumour but cannot fix or activate complement proteins, thereby preventing tumour cell lysis. 
*   **Poor Costimulatory Signals:** Tumour cells often lack the necessary costimulatory molecules (like B7) on [[antigen presenting cells]] (APCs) required to properly interact with CD28 on T cells, leading to poor immunogenicity.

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
