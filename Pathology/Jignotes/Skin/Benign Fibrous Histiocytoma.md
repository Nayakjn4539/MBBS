---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 919
---

# Benign Fibrous Histiocytoma

### Definition and Synonyms
Benign fibrous histiocytoma is a common benign nodular lesion that arises from the connective tissue of the dermis. 

Because of its variable presentation and cellular composition, it is known by several synonyms in dermatopathology:
*   [[Dermatofibroma]] (most common clinical term)
*   Histiocytoma
*   Sclerosing haemangioma
*   Fibroxanthoma
*   Xanthogranuloma

### Clinical Features
*   **Demographics:** It occurs most frequently in young and middle-aged women.
*   **Location:** The lesions are most often found on the lower extremities (legs).

### Gross Appearance
*   Presents as small, firm, solitary or multiple nodules.
*   The lesions are generally well-circumscribed but functionally **unencapsulated** within the dermis.

### Histopathology (Microscopic Features)
The diagnosis is made based on distinctive light microscopic features that highlight its mixed cellular lineage:
*   **Cellular Composition:** The tumour consists of uniform, spindle-shaped fibrohistiocytoid cells.
*   **Foamy Cells:** There is a characteristic admixture of numerous foamy histiocytes scattered among the spindle cells.
*   **Architectural Pattern:** The spindle cells radiate outward from a central focus, creating a classic **cartwheel pattern** or **storiform pattern**.

> [!warning] Diagram Alert
> Microscopic drawing of a skin biopsy showing the dermis expanded by spindle-shaped fibrohistiocytoid cells arranged in a swirling, storiform or cartwheel pattern, interspersed with distinct lipid-laden foamy histiocytes.

### Pathogenesis and Tumour Spectrum
The histogenesis of these cells is believed to be from primitive mesenchymal cells or facultative [[Scleroderma|fibroblasts]] that have the capacity to differentiate along different cell lines (both fibroblastic and histiocytic). 

Benign fibrous histiocytoma represents the benign end of a continuous spectrum of fibrohistiocytic tumours. It is important to distinguish it from its more aggressive counterparts. 

| Tumour Classification | Example | Biological Behaviour |
| :--- | :--- | :--- |
| **Benign** | Benign fibrous histiocytoma / Dermatofibroma | Small, circumscribed, non-metastasizing, cured by simple excision. |
| **Intermediate (Low-grade)** | [[Dermatofibrosarcoma protuberans]] | Locally aggressive, high recurrence rate, rare metastasis. |
| **Malignant** | Malignant fibrous histiocytoma | Highly pleomorphic, bizarre tumour giant cells, metastasizes frequently. |

### Mnemonic
To easily remember the classic presentation and histology of a **Dermatofibroma** (Benign Fibrous Histiocytoma), use the mnemonic **F-I-B-R-O**:
*   **F** – **F**emales (predominantly young to middle-aged)
*   **I** – **I**ntermingled foamy histiocytes
*   **B** – **B**enign nodule
*   **R** – **R**adiating spoke-wheel arrangement (storiform pattern)
*   **O** – **O**ften on the lower extremities (legs)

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
