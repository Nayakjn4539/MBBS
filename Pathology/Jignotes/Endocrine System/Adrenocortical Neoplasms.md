---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 900
---

# Adrenocortical Neoplasms

Adrenocortical neoplasms are tumors arising from the cortex of the adrenal gland. They are broadly classified into two main categories based on their biological behavior, clinical presentation, and morphological features: Adrenocortical adenoma and Adrenocortical carcinoma. 

### 1. Adrenocortical Adenoma
Adrenocortical adenomas are benign, typically slow-growing neoplasms of the [[adrenal cortex]].

*   **Gross Morphology:** They can be visually indistinguishable from hyperplastic nodules. The primary differentiating factor is size; hyperplastic nodules tend to be smaller than 2 cm, whereas adenomas are typically larger.
*   **Functionality:** Most adrenocortical adenomas are nonfunctional. However, a few larger adenomas may be functional and secrete excess hormones.

### 2. Adrenocortical Carcinoma
Adrenocortical carcinomas are malignant neoplasms of the adrenal cortex.

*   **Incidence:** It is considered a rare tumour.
*   **Functionality:** Unlike their benign counterparts, functional carcinomas are more common than nonfunctional ones.
*   **Prognosis:** The disease is highly aggressive with a poor prognosis; the median survival is approximately two years.
*   **Microscopic Features:** The histology is highly variable. The neoplastic cells can range from being well-differentiated (closely resembling benign adenoma cells) to highly anaplastic, characterized by the presence of bizarre monstrous giant cells.

> [!warning] Diagram Alert
> microscopic comparison between well-differentiated adrenocortical adenoma and pleomorphic adrenocortical carcinoma showing bizarre monstrous giant cells

### Comparison Table

| Feature | Adrenocortical Adenoma | Adrenocortical Carcinoma |
| :--- | :--- | :--- |
| **Behavior** | Benign, slow-growing | Malignant, aggressive |
| **Incidence** | Common | Rare tumour |
| **Size** | Usually > 2 cm (differentiates from hyperplastic nodules) | Generally large |
| **Functionality** | Mostly nonfunctional (few large ones are functional) | Functional tumors are more common |
| **Microscopy** | Well-differentiated cells | Varies from well-differentiated to bizarre monstrous giant cells |
| **Prognosis** | Excellent | Poor (Median survival ~2 years) |

*Mnemonic to remember Adrenocortical Carcinoma features:* **R**eally **F**ast **D**eath **B**y **G**iant **C**ells
*   **R**are tumor.
*   **F**unctional usually.
*   **D**eath (Median survival 2 years).
*   **B**izarre **G**iant **C**ells on microscopy.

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
