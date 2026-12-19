---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 250
---

# Tumour Markers

### Tumour Markers: Overview

Tumour markers are biochemical substances such as [[Protein|proteins]], [[Enzyme|enzymes]], [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], and cellular antigens that are elaborated by neoplastic cells and can be detected in [[blood]], urine, body fluids, or tissue samples. While they are often produced by normal body cells in small quantities, their levels are significantly elevated in association with certain types of neoplasia.

> [!warning] Diagram Alert
> Flowchart illustrating the clinical utility of tumour markers from screening and diagnosis to treatment monitoring and recurrence detection

### Clinical Utility of Tumour Markers

While tumour markers are heavily relied upon in clinical practice, their limitations must be strictly understood. They are primarily used as adjuncts rather than primary diagnostic tools.

1. **Monitoring Response to Therapy:** This is the most valuable application of tumour markers. Following successful surgical resection, [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]], or [[Breast - Radiotherapy|radiotherapy]], marker levels should rapidly decline. Persistence or reappearance of the marker signifies a residual or lurking tumour.
2. **Detection of Recurrence:** A rise in tumour marker levels often precedes clinical or radiological evidence of tumour recurrence by several months.
3. **Determining Prognosis:** Baseline levels can indicate tumour burden and biological aggressiveness. 
4. **Screening:** Generally, they lack the adequate sensitivity and specificity required to act as primary screening tools for the general population. However, some markers, such as Prostate-specific antigen (PSA), are used for screening high-risk populations, albeit with controversy due to false positives in [[benign prostatic hyperplasia]].
5. **Supportive Diagnosis:** They act as an adjunct to histopathology and cytopathology. Elevated levels mandate a tissue biopsy for a definitive diagnosis of carcinoma.

### Major Categories of Tumour Markers

#### 1. Oncofoetal Antigens
These are proteins normally expressed during embryonic life by foetal tissues but are silenced in adults. In cancer, the genes are "derepressed", leading to abnormal expression.

| Tumour Marker | Associated Neoplasms |
| :--- | :--- |
| **Alpha-foetoprotein (AFP)** | [[Hepatocellular carcinoma]], Yolk sac tumour, Non-seminomatous germ cell tumours, [[Hepatoblastoma]] |
| **Carcinoembryonic antigen (CEA)** | [[Colorectal carcinoma]], [[Pancreatic carcinoma]], Gastric carcinoma, [[Breast carcinoma]] |

#### 2. Hormones and Enzymes
Certain tumours actively secrete hormones (e.g., endocrine tumours) or enzymes specific to their tissue of origin.

| Tumour Marker | Associated Neoplasms |
| :--- | :--- |
| **[[Human chorionic gonadotropin]] (hCG)** | [[Choriocarcinoma]], Trophoblastic tumours, Non-seminomatous germ cell tumours |
| **[[Calcitonin]]** | [[Medullary carcinoma of thyroid]] |
| **[[Catecholamines]] / Vanillylmandelic acid (VMA)** |[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]], Paraganglioma |
| **Prostate-specific antigen (PSA)** | [[Prostatic adenocarcinoma]] |
| **Prostatic acid phosphatase (PAP)** | Prostatic adenocarcinoma |
| **Neuron-specific enolase (NSE)** | [[Neuroblastoma]], Small cell carcinoma of lung |
| **[[Lactate dehydrogenase]] (LDH)** | [[Lymphoma]], [[Ewing's sarcoma]] |

#### 3. Cancer Antigens and Specific Proteins
These are typically [[glycoproteins]] or mucins associated with the [[plasma membrane]] of tumour cells. 

| Tumour Marker | Associated Neoplasms |
| :--- | :--- |
| **CA-125** | Ovarian carcinoma (specifically Serous cystadenocarcinoma) |
| **CA 15-3** | Breast carcinoma |
| **CA 19-9** | Pancreatic carcinoma, Colorectal carcinoma, Biliary tract cancer |
| **Monoclonal immunoglobulins (M-protein / Bence Jones protein)** | [[Multiple myeloma]], [[Plasma Cell Neoplasms#Waldenström Macroglobulinemia\|Waldenström macroglobulinemia]] |

### Limitations and Diagnostic Pitfalls

* **Lack of Absolute Specificity:** Non-neoplastic conditions can elevate marker levels. For instance, Alpha-foetoprotein can be raised in [[Primary Biliary Cirrhosis|liver cirrhosis]] and [[Acute viral Hepatitis\|viral hepatitis]]; Prostate-specific antigen can be elevated in [[prostatitis]] and benign prostatic hyperplasia.
* **Lack of Absolute Sensitivity:** A normal tumour marker level does not definitively rule out the presence of [[Molecualr Basis of Cancer|cancer]]. For example, poorly differentiated tumours may lose the ability to produce the marker.
* **Non-Diagnostic:** No single biochemical assay is entirely diagnostic on its own. Diagnosis *must* be confirmed via histopathological examination.

> **Mnemonics for easy recall:**
> 
> To remember the **CA (Cancer Antigen)** markers:
> * **CA 15-3**: Think of a **15**-year-old female going through puberty developing **Breasts** (Breast carcinoma).
> * **CA 125**: Think of the **1** uterus and **2** fallopian tubes converging on a **5** cm large ovarian cyst (Ovarian carcinoma).
> * **CA 19-9**: Think of a long **P**ancreas & **C**olon looking like the shape of the number **9** (Pancreatic carcinoma & Colorectal carcinoma).
> 
> To remember **AFP** associations: **H**ello **Y**oung **N**eoplasm -> **H**CC, **Y**olk sac tumour, **N**on-seminomatous germ cell tumours.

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
