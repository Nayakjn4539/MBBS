---
status: pending
tags: []
subject: Dermatology
topic: Malignant Dermal Tumors
up: 293
---

# Dermatofibrosarcoma Protuberans

### Dermatofibrosarcoma Protuberans (DFSP)

Dermatofibrosarcoma protuberans (DFSP) is a locally aggressive, low-grade malignant dermal tumor that originates in the skin and has a high propensity for local recurrence but a relatively low rate of distant metastasis. 

#### Genetics and Pathogenesis
The underlying pathogenesis of DFSP is highly specific and is driven by a characteristic chromosomal translocation.
*   **Genetic Alteration:** Cytogenetic studies typically demonstrate a **t(17; 22)(22; q13) fusion**.
*   **Gene Products:** This translocation involves the fusion of the COL1A1 gene on chromosome 17 with the PDGFB gene on chromosome 22.
*   **Pathophysiology:** The resulting fusion gene leads to the continuous overproduction of platelet-derived growth factor B (PDGFB), which subsequently drives unregulated tumor cell proliferation.

#### Histopathology
The histopathological features of DFSP are distinctive and crucial for establishing a definitive diagnosis.
*   **Architecture:** The tumor presents as a subepidermal fibrotic plaque characterized by an extensive **lacy and lamellar infiltrative growth pattern** into the underlying subcutaneous tissue. 
*   **Cellular Features:** It is composed of uniform spindle cells that are arranged in a pronounced **mat-like woven pattern**. Giant cells may also be present, albeit in small numbers.
*   **Immunohistochemistry (Stains):**
    *   **CD34**: Strongly positive, acting as a key marker to distinguish DFSP from benign lesions like [[dermatofibroma]].
    *   **Nestin**: Positive; notably, the level of nestin expression directly correlates with the degree of tumor invasion.
    *   **[[Tumour Markers|S-100 protein]]**: Negative, which is highly useful in separating pigmented DFSP variants from a spindle cell melanoma.

> [!warning] Diagram Alert
> Histological comparison of the lacy, lamellar infiltrative border of DFSP invading subcutaneous fat versus the well-circumscribed pushing border of a Dermatofibroma

#### Clinical Variants
DFSP encompasses several morphological and clinical variants based on histological features and patient demographics:
*   **Bednar tumor (Pigmented DFSP):** This variant contains [[melanin]] within the tumor cells and predominantly affects persons of color. It can be differentiated from spindle cell melanoma by its negative S-100 staining.
*   **Giant cell fibroblastoma:** Recognized as the juvenile variant of DFSP. It is characterized histologically by a loose arrangement of spindle cells and the presence of multinucleated giant cells positioned adjacent to dilated spaces that resemble lymphatic vessels.
*   **Myxoid DFSP:** Recurrent DFSP can often display myxoid changes, making it histologically resemble the diffuse type of neurofibroma.

#### Differential Diagnosis
DFSP can clinically and histologically mimic several benign and malignant cutaneous entities. The differential diagnosis includes [[keloid]], large dermatofibroma, medallion-like dermal dendrocytoma, and CD34+ myxoid dermatofibrohistiocytoma. 

**Table: Differentiating DFSP from Dermatofibroma**

| Feature | Dermatofibrosarcoma Protuberans | Dermatofibroma |
| :--- | :--- | :--- |
| **Growth Pattern** | Extensive lacy and lamellar infiltrative growth | Pushing front; lacks lamellar infiltration |
| **Cellular Arrangement** | Pronounced mat-like woven pattern | Whorls of fibrous tissue (collagen trapping) |
| **CD34 Staining** | Positive | Negative |
| **Nestin Staining** | Positive | Negative |

#### Treatment and Management
Surgical eradication with stringent margin control is the cornerstone of DFSP management due to its high local recurrence rate.
*   **Surgical Intervention:** [[Mohs micrographic surgery]] is currently the treatment of choice. Utilizing this tissue-sparing technique yields a recurrence rate of merely 2%, which is vastly superior to the 11-50% recurrence rate seen with standard wide local excision.
*   **Preoperative Imaging:** A preoperative MRI can be highly beneficial in defining the extent of deeper tissue involvement, assisting in planning successful surgical clearance.
*   **Targeted Medical Therapy:** For cases involving unresectable tumors or widespread disease, imatinib mesylate (a tyrosine kinase inhibitor) has been proven effective, directly targeting the dysregulated PDGFB pathway. However, physicians must monitor for cases of tumor resistance.

> **Mnemonic for DFSP**
> **D**eep lamellar infiltration
> **F**usion gene: **t(17;22)** (COL1A1-PDGFB)
> **S**pindle cells (woven, mat-like) / **S**-100 Negative
> **P**ositive for **CD34** and **Nestin**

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
