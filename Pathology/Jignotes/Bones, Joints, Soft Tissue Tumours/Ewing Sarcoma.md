---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 963
---

# Ewing Sarcoma

### Definition and Origin
Ewing Sarcoma is a highly malignant, poorly-differentiated primary bone tumor derived from the neuroectoderm. It belongs to the broader family of primitive neuroectodermal tumours (PNET) and represents a classic example of a small round blue cell tumour. 

### Epidemiology and Clinical Features
*   **Age & Gender:** It predominantly arises in children and young adults, most typically manifesting in male children under 15 to 20 years of age. 
*   **Skeletal Distribution:** The tumor characteristically originates in the diaphysis of long bones (such as the femur). 
*   **Clinical Presentation:** Patients typically present with localized bone pain, tenderness, and an overlying soft tissue swelling. 
*   **Systemic Symptoms:** Fevers and leukocytosis are common, which frequently leads to clinical and radiological confusion with [[chronic osteomyelitis]] or [[lymphoma]]. 
*   **Metastasis:** It is a highly aggressive neoplasm with a strong propensity for early haematogenous metastasis to the lungs, liver, brain, and other skeletal sites.

### Pathogenesis and Genetics
The pathogenesis of Ewing Sarcoma is strongly driven by a specific, recurrent genetic alteration:
*   **Chromosomal Translocation:** Approximately 95% of cases harbor a reciprocal translocation, **t(11;22)(q24;q12)**. 
*   **Diagnostic Utility:** The detection of this translocation via [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) or [[fluorescence in situ hybridization]] (FISH) serves as a definitive diagnostic molecular tool.

> **Mnemonic to remember Ewing's Genetics & Features!**
> Think of the famous basketball player **Patrick Ewing**:
> * He wore jersey number **33** $\rightarrow$ Translocation is **t(11;22)** (11 + 22 = 33).
> * He played with a "small round blue" basketball $\rightarrow$ **Small round blue cell tumour**.
> * He loved eating "onions" before games $\rightarrow$ **Onion-skin appearance** on X-ray.
> * He needed plenty of energy for the game $\rightarrow$ **[[Glycogen]]** rich cells (PAS positive).

### Radiological Findings
*   **Lytic Lesion:** X-rays demonstrate a destructive, expansile lytic lesion in the diaphysis.
*   **Periosteal Reaction:** The cortex exhibits thinning and destruction with a characteristic **onion-skin appearance**, caused by layers of reactive periosteal bone deposited parallel to the bony cortex. 

### Macroscopic (Gross) Pathology
*   The tumor forms a soft, fleshy, grey-white to tan mass.
*   It typically demonstrates extensive areas of [[Tissue Necrosis|necrosis]] and [[haemorrhage]].
*   The mass frequently erodes the cortical bone, expanding extensively into the surrounding soft tissues and intermuscular septae.

### Microscopic Pathology
Histological examination is paramount in establishing the diagnosis. Typical features include:
1.  **Cellular Architecture:** The tumor is highly cellular and infiltrative, composed of sheets of tightly packed, uniform, small round blue cells that resemble [[lymphocytes]].
2.  **Cytological Features:** 
    *   The cells possess ill-defined cytoplasmic outlines and scanty, clear to vacuolated cytoplasm.
    *   The nuclei are round and uniform, displaying a finely stippled **salt and pepper chromatin** pattern and inconspicuous nucleoli. 
    *   A dual-cell population is frequently observed: larger viable cells admixed with smaller, darker cells containing shrunken, hyperchromatic nuclei (degenerated cells).
3.  **Rosette Formation:** Neoplastic cells often arrange themselves concentrically around a central fibrillar space, forming characteristic **Homer-Wright rosettes** (pseudorosettes).
4.  **Stroma and Background:** The tumor is richly vascularized with fibrovascular septae that divide the cells into irregular nests/lobules. Unlike lymphomas, it characteristically lacks an intercellular network of reticulin fibres. Acute inflammatory cell infiltrates and prominent necrosis are usually present.

> [!warning] Diagram Alert
> Microscopic representation of Ewing Sarcoma demonstrating sheets of small round blue cells with salt-and-pepper chromatin, clear cytoplasm, and classical Homer-Wright pseudorosettes

### Histochemistry and Immunohistochemistry
Special stains and immunohistochemical (IHC) profiling confirm the neuroectodermal lineage and exclude morphologic mimics:

| Stain / IHC Marker | Result in Ewing Sarcoma | Significance |
| :--- | :--- | :--- |
| **Periodic acid-Schiff (PAS)** | *Positive* | Highlights abundant intracellular glycogen granules present within the clear cytoplasm. |
| **CD99** | *Strongly Positive* | Product of the MIC-2 gene (on X and Y chromosomes); shows diffuse membranous staining. |
| **Neuron-specific enolase (NSE)** | *Positive* | Confirms neuroendocrine/neuroectodermal differentiation. |
| **Synaptophysin (SYN)** | *Positive* | Confirms neuroendocrine/neuroectodermal differentiation. |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | *Positive* | Indicates mesenchymal origin. |

### Differential Diagnosis
Because of its undifferentiated appearance, Ewing Sarcoma must be distinguished from other small round blue cell tumours of childhood:
1.  **Lymphoblastic lymphoma**: PAS negative, CD99 can be positive but will show lymphoid markers (CD45, TdT, CD3, CD20).
2.  **[[Neuroblastoma]]**: N-myc amplification, Homer-Wright rosettes present, but PAS negative and typically arises in adrenal medulla/sympathetic chain. 
3.  **[[Rhabdomyosarcoma]]**: Positive for muscle markers like Desmin, MyoD1, and Myogenin.
4.  **Chronic osteomyelitis**: Benign inflammatory process; composed of mature neutrophils, plasma cells, and necrotic bone without atypical neoplastic cells.

### Treatment and Prognosis
*   Despite its highly aggressive behavior and early metastatic potential, the tumor is highly responsive to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   Overall prognosis is strongly determined by the disease stage and total tumor volume at the time of diagnosis.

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
