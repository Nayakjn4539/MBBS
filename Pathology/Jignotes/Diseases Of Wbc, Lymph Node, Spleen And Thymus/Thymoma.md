---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 479
---

# Thymoma

### Definition and Origin
*   **Definition:** A thymoma is a primary tumour arising from the [[Simple diffusion|epithelial cells]] of the thymus gland. 
*   **Origin:** Although the [[thymus]] is a lymphoepithelial organ, the term thymoma is specifically reserved for tumours of **epithelial origin**. The tumour consists of neoplastic epithelial cells admixed with a variable number of non-neoplastic [[lymphocytes]] (reactive thymocytes).
*   **Location:** It is the most common primary tumour found in the **anterosuperior mediastinum**, accounting for 20% to 30% of tumours in this location. 
*   **Demographics:** Most patients are adults. 

### Clinical Features
The clinical presentation of thymoma varies depending on its size and functional status:
*   **Asymptomatic:** About half of the cases remain asymptomatic and are discovered incidentally during radiological imaging (like chest X-rays) or cardiothoracic surgery.
*   **Local Mass Effects (40% of cases):** Symptoms often stem from the impingement and compression of adjacent mediastinal structures. These include:
    *   Cough
    *   Dyspnoea (shortness of breath)
    *   Chest pain
    *   Compression can also distort the adjacent normal thymus and sometimes lead to the formation of thymic cysts.
*   **Systemic/Autoimmune Manifestations (30-45% of cases):** A significant number of cases are detected during the evaluation of patients presenting with [[myasthenia gravis]]. 

### Associated Autoimmune Disorders
Cortical thymomas, which are rich in thymocytes, are highly likely to be associated with autoimmune diseases. The abnormal environment of the neoplasm leads to defective selection or "education" of maturing [[T cells]] (giving rise to abnormal long-lived CD4+ and CD8+ T cells). This contributes to various autoimmune conditions:
*   **Myasthenia gravis** (most common association; presents as a paraneoplastic neuromuscular syndrome)
*   **Hypogammaglobulinaemia**
*   **[[Pure red cell aplasia]]**
*   **[[Graves Disease|Graves disease]]**
*   **Pernicious anaemia**
*   **[[Dermatomyositis]]-[[polymyositis]]**
*   **[[Cushing syndrome]]**

### Classification and Morphology
While the WHO has a complex classification based on histology, a simpler and more prognostically significant classification relies on the **surgical stage** (invasiveness) and the presence of **cytologic features of malignancy**. Based on this, there are three main subtypes:

#### 1. Benign Thymoma (Cytologically Benign and Noninvasive)
*   **Gross:** Encapsulated and non-invasive.
*   **Microscopy:** It is also called **medullary thymoma** because the neoplastic epithelial cells resemble the normal epithelial cells of the thymic medulla. 
    *   The cells are arranged in a swirling pattern.
    *   Nuclei are bland, oval to elongated, with inconspicuous nucleoli.
    *   Only a sparse number of small, reactive [[lymphoid cells]] are interspersed among the epithelial cells.

#### 2. Malignant Thymoma, Type I (Cytologically Benign but Invasive)
*   **Gross:** Locally aggressive, invading adjacent structures like the [[lung]] and pericardium.
*   **Microscopy:** Cytologically, it looks benign and lacks overt features of malignancy. It is morphologically identical to **cortical thymomas**.
    *   Neoplastic epithelial cells are polygonal with round to oval, bland nuclei and inconspicuous nucleoli.
    *   In contrast to the benign type, there is a **numerous** and dense infiltrate of small, reactive lymphoid cells interspersed among the epithelial cells.

#### 3. Malignant Thymoma, Type II (Cytologically Malignant / Thymic Carcinoma)
*   **Gross:** Highly invasive and metastatic.
*   **Microscopy:** Exhibits overt cytologic features of malignancy (anaplasia, atypia, increased mitoses).
*   Most commonly presents as **[[squamous cell carcinoma]]** or **lymphoepithelioma-like carcinoma**.

> [!warning] Diagram Alert
> Flowchart demonstrating the differentiation of thymoma based on invasiveness and cytologic features into Benign, Malignant Type 1, and Thymic Carcinoma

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
