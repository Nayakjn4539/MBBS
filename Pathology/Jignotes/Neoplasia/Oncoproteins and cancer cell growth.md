---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 213
---

# Oncoproteins and Cancer Cell Growth

### Basic Principles of Cell Growth Regulation
Normal cellular proliferation is strictly regulated by physiologic signals. In cancer, these control mechanisms are hijacked, leading to autonomous, unregulated growth. 
*   **Proto-oncogenes**: Normal cellular genes whose protein products promote cell growth and proliferation.
*   **[[Oncogenes]]**: Mutated or overexpressed versions of proto-oncogenes that function autonomously, having lost dependence on normal growth-promoting signals.
*   **Oncoproteins**: The protein products of oncogenes. They drive continuous cell proliferation because they lack the normal regulatory elements and do not respond to external inhibitory signals.

> [!warning] Diagram Alert
> flowchart showing the standard signal transduction pathway from external growth factors to cell surface receptors, through intracellular second messengers, into the nucleus activating transcription factors, and ultimately driving the cell cycle

---

### The Signal Transduction Pathway in Cancer
Cancer cells acquire **self-sufficiency in growth signals** by mutating various steps in the normal cell proliferation pathway. This occurs at five major levels:

#### 1. Growth Factors (GFs)
Normally, cells require external growth factors produced by neighboring cells (**[[paracrine signaling]]**) to proliferate. Cancer cells often acquire the ability to synthesize the same growth factors to which they are responsive, creating a continuous **autocrine loop**.
*   **Platelet-derived growth factor (PDGF):** Overexpressed in brain tumors like **glioblastoma**.
*   **Transforming growth factor alpha (TGF-α):** Overexpressed in many **sarcomas**.

#### 2. Growth Factor Receptors (GFRs)
Mutations or amplifications of growth factor receptors lead to continuous, ligand-independent signaling. These receptors are often tyrosine kinases that remain constitutively active.
*   **ERBB1 (Epidermal growth factor receptor / EGFR):** Point mutations are frequently seen in **lung adenocarcinoma**.
*   **ERBB2 (HER2/neu):** Amplification is highly characteristic of **[[breast carcinoma]]** and **ovarian carcinoma**. 
*   **c-KIT receptor:** Point mutations lead to constitutive activation in **gastrointestinal stromal tumor (GIST)**.
*   **RET receptor:** Point mutations are the hallmark of **medullary thyroid carcinoma** and **multiple endocrine neoplasia (MEN) types 2A and 2B**.

#### 3. Cytoplasmic Signal-Transducing Proteins
These proteins reside on the inner leaflet of the plasma membrane or in the cytosol, transmitting signals from receptors to the nucleus.
*   **RAS gene family:** The most commonly mutated proto-oncogene in human tumors (seen in ~30% of all cancers). A point mutation prevents the hydrolysis of GTP to GDP, trapping RAS protein in a perpetually "ON" state.
    *   **KRAS**: Associated with **colon carcinoma** and **[[pancreatic carcinoma]]**.
    *   **HRAS**: Associated with **bladder carcinoma**.
    *   **NRAS**: Associated with **[[melanoma]]**.
*   **Non-receptor tyrosine kinases:** An acquired chromosomal translocation t(9;22) creates the **Philadelphia chromosome**, fusing the **BCR gene** with the **ABL gene**. The resulting **BCR-ABL fusion protein** has constitutive tyrosine kinase activity, driving **[[chronic myeloid leukemia]] (CML)** and some types of **[[acute lymphoblastic leukemia]] (ALL)**.

#### 4. Nuclear Transcription Factors
[[Cellular Activation#Transcription Factors|Transcription factors]] regulate the expression of growth-promoting genes (like [[Cell Cycle|cyclins]]). Dysregulation leads to unchecked entry into the cell cycle. The **MYC gene** is a master transcriptional regulator of cell growth.
*   **c-MYC**: Translocation t(8;14) involving the Ig heavy chain locus leads to overexpression in **[[Burkitt lymphoma]]**.
*   **N-MYC**: Gene amplification (seen as homogeneously staining regions or double minutes on cytogenetics) is a poor prognostic factor in **[[neuroblastoma]]**.
*   **L-MYC**: Gene amplification is associated with **small cell lung carcinoma**.

#### 5. Cell Cycle Regulators
Progression through the cell cycle, particularly the G1/S transition, is regulated by **cyclins** and **cyclin-dependent kinases (CDKs)**. Mutations here directly uncouple the cell from external growth control.
*   **Cyclin D1**: Translocation t(11;14) juxtaposes the Cyclin D1 locus with the IgH locus, driving its overexpression in **[[mantle cell lymphoma]]**.
*   **CDK4**: Amplification is seen in **melanoma**, **sarcoma**, and **glioblastoma**.

---

### Summary of Major Oncogenes and Associated Neoplasms

| Oncogene Category | Target Gene | Mechanism of Activation | Associated Neoplasms |
| :--- | :--- | :--- | :--- |
| **Growth Factors** | *PDGF-B* | Overexpression | [[Astrocytoma]], [[Osteosarcoma]] |
| **Receptor Tyrosine Kinases** | *ERBB2* (*HER2/neu*) | Amplification | Breast carcinoma, Ovarian carcinoma |
| | *RET* | Point mutation | Medullary thyroid carcinoma, MEN 2A, MEN 2B |
| | *c-KIT* | Point mutation | Gastrointestinal stromal tumor (GIST) |
| **Signal Transducers** | *KRAS* | Point mutation | Colon carcinoma, Pancreatic carcinoma |
| | *ABL* (*[[Chronic Myeloid Leukemia\|BCR-ABL]]*) | Translocation t(9;22) | Chronic myeloid leukemia (CML), Acute lymphoblastic leukemia (ALL) |
| | *BRAF* | Point mutation | Melanoma, [[Hairy cell leukemia]], Papillary thyroid carcinoma |
| **Transcription Factors** | *c-MYC* | Translocation t(8;14) | Burkitt lymphoma |
| | *N-MYC* | Amplification | Neuroblastoma |
| | *L-MYC* | Amplification | Small cell lung carcinoma |
| **Cell Cycle Regulators** | *Cyclin D1* | Translocation t(11;14) | Mantle cell lymphoma |
| | *CDK4* | Amplification | Melanoma, Glioblastoma |

---

### Helpful Mnemonics

> **Mnemonic for MYC Gene Associations:**
> *   **C**-MYC = **C**hildhood jaw tumor (**Burkitt lymphoma**)
> *   **N**-MYC = **N**erve-related tumor (**Neuroblastoma**)
> *   **L**-MYC = **L**ung tumor (**Small cell lung carcinoma**)

> **Mnemonic for RAS Mutations (K-H-N):**
> *   **K**RAS = **K**olon and **K**rease (Pancreas)
> *   **H**RAS = **H**ematuria (**Bladder carcinoma**)
> *   **N**RAS = **N**evus (**Melanoma**)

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
