---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 546
---

### Small Cell Carcinoma of the Lung

**Overview**
Small cell carcinoma (SCLC) is a highly malignant, aggressive subtype of bronchogenic carcinoma that is predominantly located in the central or hilar regions of the lung. It exhibits a very strong etiologic relationship with cigarette smoking. 

**Pathogenesis and Cell of Origin**
*   **Cell of Origin:** The tumor is derived from the neuroendocrine cells of the bronchial mucosa, specifically the argentaffin cells or Kulchitsky cells.
*   **Molecular Genetics:** The molecular pathogenesis of SCLC frequently involves the loss of chromosome 3p, mutations in the p53 gene, and amplification of the L-MYC oncogene. 

**Morphology**
*   **Gross Appearance:** It typically presents as a pale, friable hilar mass that arises from a major bronchus, often growing rapidly to occlude the bronchial lumen and directly invade surrounding peribronchial lung tissue and lymph nodes.
*   **Microscopic Appearance:**
    *   The tumor is composed of uniform, small cells (slightly larger than resting lymphocytes) with very sparse, ill-defined cytoplasm.
    *   The nuclei are dense, round, or oval, with finely granular nuclear chromatin that is classically described as salt and pepper chromatin.
    *   Nucleoli are inconspicuous or completely absent, and there is high mitotic activity.
    *   **Nuclear moulding:** Due to the sparse cytoplasm and tight packing of tumor cells, the nuclei conform to the shapes of adjacent cells.
    *   **Azzopardi effect:** Extensive areas of necrosis are characteristic; the DNA released from necrotic tumor cells heavily encrusts the walls of adjacent blood vessels, causing them to stain intensely basophilic.
    *   The tumor cells are often organized into cords, aggregates, ribbons, or form Homer-Wright pseudorosettes around small blood vessels.
*   **Histologic Subtypes:** 
    1.  **Oat cell carcinoma:** Composed of classic small cells resembling oat grains.
    2.  **Intermediate cell type:** Composed of slightly larger cells with more abundant cytoplasm, organized into lobules.
    3.  **Combined small cell carcinoma:** Contains a definite component of small cell carcinoma admixed with a non-small cell component, such as [[squamous cell carcinoma]] or [[adenocarcinoma]].

> [!warning] Diagram Alert
> A microscopic field showing small round blue tumor cells with scant cytoplasm, 'salt and pepper' nuclear chromatin, nuclear moulding, and basophilic DNA encrustation of blood vessel walls (Azzopardi effect)

**Immunohistochemistry and Tumor Markers**
Because of its neuroendocrine origin, the tumor cells contain dense-core neurosecretory granules that can be detected via electron microscopy. On immunohistochemistry, SCLC stains strongly positive for several neuroendocrine markers:
*   Neuron-specific enolase (NSE)
*   Chromogranin
*   Synaptophysin
*   Bombesin

**Clinical Features and Paraneoplastic Syndromes**
SCLC is notorious for producing ectopic hormones and peptides, leading to distinct [[Hepatocellular Carcinoma#Paraneoplastic Syndromes|paraneoplastic syndromes]]:
*   **Syndrome of inappropriate antidiuretic hormone (SIADH):** Ectopic production of [[antidiuretic hormone]] (ADH) leading to water retention and severe hyponatremia.
*   **[[Cushing Syndrome|Cushing's syndrome]]:** Driven by the ectopic production of [[adrenocorticotropic hormone]] (ACTH).
*   **[[Lambert-Eaton myasthenic syndrome]]:** An immunologic neuromuscular disorder caused by autoantibodies directed against presynaptic voltage-gated calcium channels, leading to muscle weakness.

> **Mnemonic for Small Cell Lung Carcinoma:**
> Remember the acronym **SCLC**:
> **S** - **S**moking associated / **S**alt and pepper chromatin / **S**IADH
> **C** - **C**entrally located / **C**ushing's syndrome / **C**hromogranin positive
> **L** - **L**-myc amplification / **L**ambert-Eaton syndrome
> **C** - **C**hemotherapy responsive

**Treatment and Prognosis**
*   Unlike non-small cell lung carcinomas, SCLC is typically widely disseminated at the time of diagnosis and is generally not amenable to surgical resection. 
*   It exhibits a very fast growth rate and is highly responsive initially to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] and [[Breast - Radiotherapy|radiotherapy]]. 
*   Despite this initial sensitivity, the overall prognosis remains extremely poor due to the near-universal occurrence of rapid relapses and early hematogenous metastasis.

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
