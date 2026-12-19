---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 545
---
# Squamous Cell Carcinoma Lung

### Etiology and Risk Factors
[[Squamous cell carcinoma]] (epidermoid carcinoma) is a major histologic subtype of bronchogenic carcinoma falling under the broader category of non-small cell lung carcinoma (NSCLC).
*   **Smoking:** Exhibits the strongest association with tobacco smoking among all lung cancers. 
*   **Gender:** Historically and currently more common in males, reflecting smoking patterns.
*   **Other factors:** Environmental pollutants, industrial carcinogens (e.g., asbestos, uranium, polycyclic aromatic hydrocarbons), and chronic scarring.

### Pathogenesis and Evolution
The development of squamous cell carcinoma follows a well-defined sequence of epithelial changes driven by chronic irritation (like smoke) and genetic mutations (such as p53 mutation, RB mutation, and chromosome 3p loss).

> [!warning] Diagram Alert
> Flowchart depicting the stepwise evolution from normal respiratory epithelium to invasive squamous cell carcinoma

1.  **Normal Epithelium:** Pseudostratified ciliated columnar epithelium.
2.  **Squamous Metaplasia:** Replacement of normal respiratory epithelium by stratified squamous epithelium in response to chronic injury.
3.  **Squamous Dysplasia:** Appearance of cellular atypia, pleomorphism, and loss of basal polarity.
4.  **Carcinoma in situ (CIS):** Full-thickness cytological atypia without breaching the basement membrane.
5.  **Invasive Squamous Cell Carcinoma:** Tumor cells penetrate the basement membrane and invade the underlying peribronchial tissue and lung parenchyma.

### Anatomic Location
*   **Central Location:** The vast majority arise centrally in the hilar region from the major bronchi (1st, 2nd, and 3rd order bronchi). 
*   **Peripheral:** A recent increase in incidence is noted for peripheral lesions, though central tumors remain the classic presentation.

### Morphology

#### Gross Features
*   **Origin:** Begins as a small, roughened area or mucosal thickening on the bronchial mucosa, frequently at a bifurcation.
*   **Tumor Mass:** Grows into an irregular, warty, or cauliflower-like friable mass (1 to 5 cm in diameter) that fungates into the bronchial lumen, causing partial or complete obstruction.
*   **Cut Surface:** Yellowish-white to grey-white, firm, and fleshy.
*   **Secondary Changes:** Extensive focal coagulative necrosis and hemorrhage are common, often leading to the formation of macroscopic cavitary lesions. Distal to the obstruction, patients frequently develop bronchopneumonia, [[lung abscess]], or [[bronchiectasis]].

#### Microscopic Features
The tumor demonstrates features of squamous differentiation, graded by the degree of cellular atypia and keratinization:
*   **Keratin Pearls (Horn Pearls):** Concentric laminations of acellular keratin found in the center of tumor cell nests. Abundant in well-differentiated tumors.
*   **Intercellular Bridges:** Visible desmosomal attachments between adjacent squamous cells, appearing as tiny prickly processes.
*   **Individual Cell Keratinization:** Cells exhibiting abundant, dense, highly eosinophilic (pink) cytoplasm.
*   **Atypia:** Large, pleomorphic nuclei, prominent nucleoli, hyperchromasia, and abnormal mitotic figures. 
*   *Poorly Differentiated Variants:* Lack prominent keratin pearls and intercellular bridges, presenting as highly atypical sheets of cells.

> [!warning] Diagram Alert
> Microscopic drawing showing nests of malignant squamous cells with central pink keratin pearls and visible intercellular bridges (desmosomes) connecting the tumor cells

### Immunohistochemistry (IHC) and Molecular Markers
To differentiate from [[adenocarcinoma]] and small cell carcinoma, the following IHC markers are characteristic of squamous cell carcinoma:
*   **Positive Markers:** Cytokeratin (CK), p63, and p40 (a newer, highly specific marker).
*   **Negative Markers:** Mucin stains, TTF-1, Napsin A, and neuroendocrine markers (Chromogranin, Synaptophysin) are typically absent.

### Clinical Features and Complications
*   **Airway Obstruction:** Since it is centrally located, it commonly occludes major bronchi, leading to distal atelectasis, chronic cough, and [[Common Respiratory symptoms#Hemoptysis|hemoptysis]] (blood in sputum).
*   **Direct Invasion:** The tumor can spread directly into adjacent structures, including the pleural cavity, pericardium, and great vessels.
*   **Pancoast Syndrome:** If located at the lung apex, it can compress the cervical sympathetic plexus, causing [[Horner's Syndrome|Horner syndrome]] (ipsilateral ptosis, miosis, anhidrosis) and destruction of the 1st and 2nd ribs.
*   **Metastasis:** Spreads via lymphatic routes to hilar lymph nodes and mediastinal lymph nodes, and later hematogenously to the adrenal glands, liver, brain, and bones.

#### Paraneoplastic Syndrome
*   **[[Hypercalcemia]]:** This is the most common [[paraneoplastic syndrome]] associated with squamous cell carcinoma of the lung. It is caused by the ectopic tumor secretion of **[[Parathyroid Hormone-related Peptide]] (PTHrP)**, leading to elevated serum calcium, bone resorption, and potential renal complications.

---
**Funny and Easy to Remember Mnemonic**
Remember the **4 C's** of Squamous Cell Carcinoma of the Lung:
*   **C**entral location
*   **C**igarettes (Strong smoking association)
*   **C**avitation (Necrosis leading to cavitary lesions)
*   **C**alcium elevation (Hypercalcemia due to PTHrP)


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
