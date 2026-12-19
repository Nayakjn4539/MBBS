---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 206
---

# Differentiation of Cells

### Definition of Differentiation
Differentiation refers to the extent to which neoplastic cells morphologically and functionally resemble their normal parent tissue or cell of origin. It is a fundamental concept in neoplasia used to determine the biological behaviour and clinical grade of a tumour. 

### Degrees of Differentiation
Tumours are classified based on their level of resemblance to the normal native tissue:
*   **Well-differentiated:** The tumour cells closely mimic the structure and function of the normal tissue of origin. (e.g., well-differentiated [[squamous cell carcinoma]] forms normal-appearing keratin pearls; well-differentiated [[adenocarcinoma]] forms clearly recognizable glands).
*   **Moderately differentiated:** The tumour cells show an intermediate morphological resemblance that lies between well and poorly differentiated states.
*   **Poorly differentiated:** The cells have very little resemblance to their cell of origin.
*   **Undifferentiated (Anaplastic):** The cells lack any morphological or functional resemblance to the parent tissue. This complete lack of differentiation is termed [[anaplasia]].

### Differentiation in Benign vs. Malignant Tumours
A critical discriminator between benign and malignant neoplasms is their level of differentiation.

| Feature | Benign Tumours | Malignant Tumours |
| :--- | :--- | :--- |
| **Degree of Differentiation** | Almost always well-differentiated. | Wide range; varies from well-differentiated to completely undifferentiated (anaplastic). |
| **Tissue Architecture** | Closely resembles the normal native tissue. | Usually shows disordered architecture and loss of polarity. |
| **Functional Capacity** | Often retain the specialized functional activities of the parent tissue (e.g., endocrine adenomas secreting hormones). | May lose functional capacity. Highly anaplastic tumours typically lose all specialized functional activities. |

### Functional Differentiation
Just as morphological differentiation varies, the functional capabilities of a tumour cell parallel its physical appearance:
*   **Retained Function:** Well-differentiated tumours often retain normal functions. For example, a well-differentiated [[hepatocellular carcinoma]] may continue to elaborate [[bile]], and a well-differentiated endocrine tumour may secrete characteristic Functional Organization Of The Human Body And Control Of Internal Environment. 
*   **Lost Function:** Highly anaplastic tumours completely lose their specialized functional activities.
*   **Acquired Function:** Sometimes, undifferentiated tumours acquire unanticipated functions, such as the ectopic hormone production seen in bronchogenic carcinomas.

### Anaplasia (Lack of Differentiation)
Anaplasia literally translates to "to form backward" or a reversal of differentiation to a more primitive level. It is the hallmark of [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]]. Malignant neoplasms composed entirely of undifferentiated cells are termed anaplastic tumours.

#### Morphological Features of Anaplasia
Anaplastic cells display characteristic cytological abnormalities that serve as microscopic criteria for malignancy:

1.  **Pleomorphism:** Marked variation in both the size and shape of the tumour cells and their nuclei.
2.  **Nuclear abnormalities (Nuclear Atypia):** 
    *   **Increased Nuclear-cytoplasmic ratio (N:C ratio):** Normal cells have an N:C ratio of 1:4 or 1:6, whereas anaplastic cells may approach a 1:1 ratio.
    *   **Nuclear hyperchromasia:** Nuclei appear dark and deeply stained due to abundant, clumped, and coarse chromatin.
    *   **Prominent nucleoli:** Single or multiple abnormally large nucleoli may be present.
3.  **Atypical mitoses:** While benign tumours may have rare, normal mitoses, anaplastic tumours exhibit frequent and bizarre mitotic figures (e.g., tripolar, quadripolar, or multipolar spindles).
4.  **Loss of polarity:** The orientation of cells to one another and to supporting structures (like the basement membrane) is severely disturbed. The cells grow in a disorganized, haphazard fashion.
5.  **Tumour giant cells:** Formation of extremely large cells containing a single huge polymorphic nucleus or multiple hyperchromatic nuclei (e.g., Reed-Sternberg cells in [[Hodgkin lymphoma]]).

> **Mnemonic for Features of Anaplasia:**
> **P L A N T**
> **P**leomorphism
> **L**oss of polarity
> **A**bnormal / Atypical mitoses
> **N**uclear atypia (Hyperchromasia, high N:C ratio)
> **T**umour giant cells

> [!warning] Diagram Alert
> A histological illustration comparing normal, well-differentiated, and anaplastic (poorly differentiated) cellular architecture, emphasizing pleomorphism, nuclear hyperchromasia, and loss of polarity

### Role of Differentiation in Tumour Grading
Tumour grading is the microscopic assessment of the degree of differentiation of a cancer, alongside architectural features and the number of mitotic figures. It attempts to predict the clinical aggressiveness of the neoplasm. 
A common 4-tier grading system classifies tumours based on the percentage of anaplastic cells:
*   **Grade I (Low Grade):** Well-differentiated (less than 25% anaplastic cells). Associated with a better prognosis.
*   **Grade II (Intermediate Grade):** Moderately differentiated (25–50% anaplastic cells).
*   **Grade III (High Grade):** Poorly differentiated (50–75% anaplastic cells).
*   **Grade IV (High Grade / Anaplastic):** Undifferentiated or anaplastic (more than 75% anaplastic cells). Associated with an aggressive clinical course and poorer prognosis.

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
