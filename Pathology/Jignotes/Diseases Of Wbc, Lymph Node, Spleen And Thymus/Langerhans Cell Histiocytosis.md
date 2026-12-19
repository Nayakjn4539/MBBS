---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 473
---

# Langerhans Cell Histiocytosis

### Langerhans Cell Histiocytosis (LCH)

**Langerhans Cell Histiocytosis (LCH)** is a rare group of neoplastic disorders characterized by the abnormal clonal proliferation of immature dendritic cells (specifically [[Langerhans Cell Histiocytosis|Langerhans cells]], which act as [[Antigen Presenting Cells|antigen-presenting cells]]) admixed with a variable number of reactive inflammatory cells.

#### Pathogenesis and Genetics
*   **Clonal Proliferation**: The disease is driven by the abnormal proliferation of Langerhans cells.
*   **Genetic Mutation**: The hallmark genetic anomaly is the **[[Malignant Melanoma|BRAF V600E mutation]]**. 
    *   *High-Yield Exam Fact*: The BRAF V600E mutation is also notably seen in Papillary carcinoma of the thyroid, [[Hairy cell leukemia]], and [[Pilocytic astrocytoma]].

#### Morphological Features
The diagnosis of Langerhans Cell Histiocytosis heavily relies on identifying the characteristic cytologic features of the neoplastic cells alongside the appropriate background cellularity.

*   **Light Microscopy**:
    *   **Neoplastic Cells**: The proliferating Langerhans cells are large with moderately abundant, pale cytoplasm.
    *   **Nuclear Features**: The nuclei are characteristically folded, lobulated, or grooved, classically described as having **coffee bean nuclei** or exhibiting a longitudinal nuclear groove.
    *   **Background Infiltrate**: The tumor cells are characteristically admixed with variable numbers of [[Neutrophil Structure and Function|eosinophils]] (which are often prominent), [[lymphocytes]], plasma cells, and [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Electron Microscopy (EM)**:
    *   Demonstrates pathognomonic **Birbeck granules** in the cytoplasm of the Langerhans cells.
    *   These granules are rod-like, tubular structures with a characteristic periodicity and a dilated terminal end, giving them a classic **tennis racquet appearance**.
*   **Immunohistochemistry (IHC)**:
    *   The neoplastic cells characteristically express specific Langerhans cell markers: **CD1a** and **S100**.
    *   They are also positive for HLA-DR.

> [!warning] Diagram Alert
> Electron microscopy showing the cytoplasm of a Langerhans cell with characteristic Birbeck granules demonstrating the classic tennis racquet appearance

#### Clinical Syndromes of Langerhans Cell Histiocytosis
LCH presents in three primary clinico-pathologic forms based on the extent of systemic involvement and the age of presentation.

| Clinical Syndrome | Also Known As | Age Group | Key Clinical Features & Organ Involvement | Prognosis & Course |
| :--- | :--- | :--- | :--- | :--- |
| **Unifocal / Multifocal Unisystem LCH** | Eosinophilic granuloma | Older children and adults | Typically arises within the medullary cavities of bones (commonly the calvaria, ribs, and femur). Can be asymptomatic or present with bone pain and pathologic fractures. | Indolent course. May heal spontaneously or be cured by local excision or localized irradiation. |
| **Multifocal Unisystem LCH** | Hand-Schüller-Christian disease | Young children | Characterized by the classic clinical triad: 1. **Lytic skull defects** (calvarial bone defects)<br>2. **[[Diabetes insipidus]]** (due to involvement of the posterior pituitary stalk or [[Adrenal Gland\|hypothalamus]])<br>3. **Exophthalmos** (proptosis) | Many experience spontaneous regression; others require chemotherapy. |
| **Multifocal Multisystem LCH** | Letterer-Siwe disease | Infants and children (<2 years old) | Highly aggressive systemic disease. Presents with acute symptoms: fever, skin rash (seborrheic eruption), weight loss, anemia, bleeding disorders, [[Chronic Liver Disease\|hepatosplenomegaly]], and generalized lymphadenopathy. Cystic bony lesions may also be present. | Poor prognosis. Highly aggressive and often fatal without intensive chemotherapy. |

> **Mnemonic for Hand-Schüller-Christian Triad**: 
> **"CDE"**
> **C**alvarial defects
> **D**iabetes insipidus
> **E**xophthalmos

#### Treatment Modalities
*   **Localized Disease** (Eosinophilic granuloma): Observation (spontaneous regression is possible), surgical excision, or local radiation therapy.
*   **Disseminated/Aggressive Disease** (Letterer-Siwe disease, extensive Hand-Schüller-Christian disease): Requires systemic chemotherapy.
*   **Targeted Therapy**: In patients with recurrent or refractory disease harboring the mutation, **BRAF inhibitors** are actively utilized and show efficacy, although they are generally combined with chemotherapy for sustained response.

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
