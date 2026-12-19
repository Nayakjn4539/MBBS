---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 248
---

# Immunohistochemistry

### Immunohistochemistry (IHC) in Neoplasia

Immunohistochemistry (IHC) is an immunological and biochemical technique used to identify and localize specific cellular components (antigens) within a cell or tissue. This is achieved by utilizing specific [[monoclonal antibodies]] or [[polyclonal antibodies]] that bind to target antigens, followed by visualization using a color-producing enzymatic reaction or fluorescent dye. 

#### Core Principle and Technique
1. **Tissue Fixation:** Tissues are optimally fixed in 10% neutral buffered formalin and embedded in paraffin blocks.
2. **Antigen Retrieval:** Formalin creates protein cross-linkages that mask antigenic sites. These are unmasked via heat-induced or enzyme-induced antigen retrieval methods.
3. **Primary Antibody Application:** A specific antibody directed against the tumor antigen is applied to the tissue section.
4. **Detection System:** A secondary antibody linked to a fluorochrome or an enzyme (like [[alkaline phosphatase]] or horseradish peroxidase) binds to the primary antibody, producing a visible color signal upon adding a substrate.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential steps of immunohistochemistry from formalin fixation and antigen retrieval to antibody binding and chromogenic visualization under a light microscope

#### Major Applications of IHC in Neoplasia

**1. Categorization of Undifferentiated Malignant Tumors**
Highly anaplastic or undifferentiated neoplasms (e.g., small round cell tumors, spindle cell tumors) often lack morphological features that define their cellular origin on routine H&E stains. IHC identifies highly specific [[intermediate filaments]] and cellular proteins to classify these tumors.

**2. Determination of the Origin of Metastatic Tumors**
When a patient presents with a metastatic tumor of unknown primary origin, a panel of tissue-specific IHC markers can be used to pinpoint the primary organ site (e.g., [[Thyroglobulin]] for thyroid, Prostate-specific antigen for prostate).

**3. Identification of Prognostic and Predictive Markers**
IHC is vital in guiding targeted therapy and predicting the clinical outcome by detecting specific receptor expressions on tumor cells:
*   **[[Breast carcinoma]]:** Detection of Estrogen receptor (ER) and Progesterone receptor (PR) predicts the response to anti-estrogen therapies (e.g., Tamoxifen). 
*   **Breast carcinoma and [[Gastric adenocarcinoma]]:** Overexpression of HER2/neu (c-erbB-2) predicts response to [[Trastuzumab]] therapy.
*   **B-cell lymphoma:** CD20 positivity predicts response to [[Rituximab]].

#### Important IHC Markers in Tumor Diagnosis

| Marker / Antigen | Target Cell / Tissue Type | Associated Neoplasms |
| :--- | :--- | :--- |
| **Cytokeratin (CK)** | All [[Simple diffusion\|epithelial cells]] | Carcinoma, Mesothelioma |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | Mesenchymal cells | Sarcoma (present in all sarcomas), [[Melanoma]] |
| **Desmin** | Muscle cells | Myogenic tumors (e.g., [[Rhabdomyosarcoma]], [[Leiomyosarcoma]]) |
| **Glial fibrillary acidic protein (GFAP)** | Glial cells | Glial tumors (e.g., [[Astrocytoma]], Glioblastoma multiforme) |
| **Neurofilament (NF)** | Neurons & neural crest | Neural tumors (e.g., [[Neuroblastoma]]) |
| **Leukocyte common antigen (LCA / CD45)** | [[White Blood Cells\|Leukocytes]] (Lymphoid cells) | Malignant lymphoma |
| **HMB-45, [[Tumour Markers\|S-100]], Melan-A** | Melanocytes | [[Malignant melanoma]] |
| **Chromogranin, Synaptophysin, Neuron-specific enolase (NSE)** | Neuroendocrine cells | Neuroendocrine tumors (e.g., Carcinoid tumor, [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]], Small cell lung carcinoma) |
| **CD99, MIC2** | Mesenchymal stem cells | [[Ewing's sarcoma]] / PNET |
| **vWF, CD31, CD34, VEGF** | Endothelial cells | Vascular tumors (e.g., [[Angiosarcoma]]) |
| **DOG1, c-Kit (CD117)** | Interstitial cells of Cajal | Gastrointestinal stromal tumor (GIST) |
| **Hep Par 1, Arginase 1** | Hepatocytes | [[Hepatocellular carcinoma]] |
| **Calretinin, CK 5/6** | Mesothelial cells | [[Malignant mesothelioma]] |

#### Key Diagnostic Panels

**Small Round Blue Cell Tumors (Childhood)**
*   **Lymphoblastic lymphoma:** TdT+, CD45+, CD3+ (T-cell) or CD20+ (B-cell)
*   **Neuroblastoma:** NSE+, Synaptophysin+, Chromogranin+
*   **Ewing's sarcoma:** CD99+, MIC2+, PAS+
*   **Rhabdomyosarcoma:** Desmin+, MyoD1+, Myogenin+
*   **[[Wilm's tumours|Wilms tumor]] (Blastema predominant):** WT1+, Cytokeratin+

**Unknown Primary Markers Profiling**
*   **CK7+ / CK20+:** Bladder carcinoma, [[Pancreatic carcinoma]]
*   **CK7- / CK20-:** Hepatocellular carcinoma, [[Renal cell carcinoma]]
*   **CK7+ / CK20-:** Cancers of female genital tract, lung, breast, thyroid
*   **CK7- / CK20+:** [[Colorectal carcinoma]]

> **Mnemonic to Remember Intermediate Filaments in IHC:**
> **C**ancer **C**ells **V**ery **S**eldom **D**o **M**uscle **G**ymnastics
> *   **C**ytokeratin = **C**arcinoma (Epithelial)
> *   **V**imentin = **S**arcoma (Mesenchymal)
> *   **D**esmin = **M**uscle (Myogenic)
> *   **G**FAP = **G**lial (Astrocytoma)
> 
> **Mnemonic for Malignant Melanoma markers:**
> **M**elanoma **H**its **S**kin
> *   **M**elan-A
> *   **H**MB-45
> *   **S**-100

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
