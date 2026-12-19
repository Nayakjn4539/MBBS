---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 655
---

# Hepatoblastoma

**Overview and Pathogenesis**
*   **Definition:** Hepatoblastoma (also referred to as an embryoma) is a malignant, primary liver tumor that predominantly occurs in infancy and early childhood.
*   **Cytomorphology:** Morphologically, it is classically categorized under the umbrella of Small round blue cell tumors. These neoplasms are characterized by primitive, undifferentiated cells with a high nuclear-cytoplasmic ratio, hyperchromatic nuclei, and scanty cytoplasm.
*   **Architectural Patterns:** On histology, the primitive blastemal cells can sometimes aggregate to form structural patterns like rosettes.

**Diagnostic Biomarkers**
*   The hallmark tumor marker for Hepatoblastoma is [[Alpha Fetoprotein|Alpha-fetoprotein]] ([[Acute flaccid paralysis|AFP]]). 
*   AFP is an oncofetal antigen normally synthesized during embryonic development. An abnormal elevation in postnatal life serves as a highly sensitive marker for specific malignancies, primarily Hepatoblastoma, [[Hepatocellular carcinoma]], and Yolk sac tumor.
*   Evaluating serum AFP levels is critical not only for the initial diagnosis but also as a biochemical tool to monitor therapeutic response and disease recurrence.

> [!warning] Diagram Alert
> Diagnostic flowchart illustrating the workup of an infant presenting with an abdominal mass, utilizing serum AFP levels and liver biopsy to differentiate Hepatoblastoma from other pediatric neoplasms

**Differential Diagnosis**
As an expert pathologist, you must distinguish Hepatoblastoma from other AFP-secreting tumors and other Small round blue cell tumors presenting in the pediatric age group. 

**Table 1: Differential Diagnosis of AFP Positive Tumors**

| Tumor Type | Key Clinicopathological Characteristics |
| :--- | :--- |
| **Hepatoblastoma** | Occurs predominantly in infants and young children; presents as a primary hepatic mass; shows Small round blue cell tumor morphology. |
| **Hepatocellular Carcinoma** | Occurs typically in adults; strongly associated with Hepatitis B virus, [[Hepatitis C\|Hepatitis C virus]], and pre-existing [[Primary Biliary Cirrhosis\|liver cirrhosis]]; features malignant cells arranged in trabecular or pseudoglandular patterns. |
| **Yolk Sac Tumor** | A highly aggressive Germ cell tumor usually affecting children < 5 years; characterized histologically by Schiller-Duval bodies and intra-cytoplasmic hyaline globules. |

**Table 2: Differential Diagnosis of Small Round Blue Cell Tumors**

| Tumor | Diagnostic Histopathological Findings |
| :--- | :--- |
| **Hepatoblastoma** | Primary tumor of the liver; associated with elevated AFP. |
| **[[Neuroblastoma]]** | Frequently presents as an adrenal mass or abdominal mass; associated with N-myc gene amplification; displays Homer Wright rosettes; positive for Neuron Specific Enolase (NSE). |
| **[[Retinoblastoma]]** | Primary intraocular tumor; classically forms Flexner-Wintersteiner rosettes. |
| **[[Ewing's Sarcoma]]** / **PNET** | Arises in the diaphysis of long bones; positive for CD99 and MIC 2; stains positive with Periodic Acid Schiff (PAS) due to glycogen; may form Homer Wright rosettes. |
| **[[Medulloblastoma]]** | Most common pediatric CNS malignancy located in the posterior fossa; shows Homer Wright rosettes. |
| **Wilms Tumor** (Nephroblastoma) | Primary renal tumor; associated with WT1 gene/WT2 gene mutations; triphasic histology containing blastemal, epithelial, and mesenchymal components. |
| **[[Rhabdomyosarcoma]]** | Displays skeletal muscle differentiation; immunohistochemistry is positive for Myogenin, Desmin, and Myo D1. |

**Mnemonic to Remember Pediatric Small Round Blue Cell Tumors:**
**"Homer Rarely Eats Mints, Walnuts, Nor Raisins"**
*   **H**omer = **Hepatoblastoma**
*   **R**arely = **Rhabdomyosarcoma**
*   **E**ats = **Ewing's Sarcoma**
*   **M**ints = **Medulloblastoma**
*   **W**alnuts = **Wilms Tumor**
*   **N**or = **Neuroblastoma**
*   **R**aisins = **Retinoblastoma**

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
