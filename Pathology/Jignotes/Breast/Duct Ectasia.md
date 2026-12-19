---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 840
---

# Duct Ectasia

*Please note: The comprehensive details below are drawn from outside the given sources, which only list this entity in their indices as a benign, non-neoplastic, and inflammatory condition of the breast. You may want to independently verify this external medical information.*

### Mammary Duct Ectasia

#### 1. Definition and Overview
Mammary duct ectasia (historically referred to as plasma cell mastitis or comedo mastitis) is a benign, non-neoplastic condition of the breast. It is primarily characterized by the abnormal dilatation (ectasia) of the subareolar ducts, which become filled with inspissated, lipid-rich secretions, subsequently leading to a prominent periductal inflammatory response.

#### 2. Epidemiology and Risk Factors
*   **Age:** Most commonly affects women in their perimenopausal or postmenopausal years (typically 40 to 60 years of age).
*   **Parity:** Classically seen in multiparous women.
*   **Lifestyle:** There is a well-documented, strong clinical association with cigarette smoking.

#### 3. Aetiopathogenesis
The exact underlying trigger is not entirely understood, but the pathogenesis follows a predictable sequence:
1.  **Stagnation of Secretions:** Desquamated cellular debris and lipid-rich secretions accumulate within the lactiferous ducts.
2.  **Ductal Dilatation:** The buildup of this material leads to progressive dilatation of the major mammary ducts.
3.  **Epithelial Disruption:** The lining ductal epithelium undergoes pressure atrophy and eventually ulcerates or ruptures.
4.  **Inflammatory Reaction:** The spillage of the lipid-rich, highly irritating intraluminal contents into the surrounding periductal stroma elicits an intense chronic inflammatory reaction.
5.  **Fibrosis:** Chronic inflammation eventually leads to pronounced periductal fibrosis, which causes anatomical distortion and tethering of the overlying tissue.

`> [!warning] Diagram Alert
> flowchart showing the pathogenesis of mammary duct ectasia starting from inspissated ductal secretions to duct dilatation, rupture, subsequent chronic inflammatory reaction with macrophages and plasma cells, and final periductal fibrosis leading to nipple retraction`

#### 4. Clinical Features
Mammary duct ectasia is of paramount clinical importance because its presentation strongly mimics [[breast carcinoma]].
*   **Subareolar Mass:** Presents as an irregular, poorly circumscribed, firm-to-hard palpable mass directly beneath the areola.
*   **Nipple Discharge:** Often produces a thick, sticky, "cheesy" discharge that can be multi-colored (white, green, brown, or blood-tinged).
*   **[[Nipple Disorders#Nipple Retraction|Nipple Retraction]]:** Contraction of the periductal fibrosis causes tethering of the skin and retraction or inversion of the nipple, closely simulating a malignant scirrhous carcinoma.
*   **Pain and Erythema:** May present with localized pain, tenderness, and occasionally overlying skin erythema.

#### 5. Morphology
**Gross Features:**
*   The affected breast tissue shows dilated, ropy mammary ducts often visible to the naked eye.
*   When sectioned, the cut surface exudes thick, pasty, cheese-like material from the dilated ducts.
*   The surrounding stroma is indurated, firm, and white due to prominent reactive fibrosis.

**Microscopic Features:**
*   **Ductal Changes:** Markedly dilated ducts containing amorphous, granular, lipid-rich, eosinophilic debris. The normal columnar epithelium is typically thinned, flattened, or completely destroyed.
*   **Inflammatory Infiltrate:** The periductal stroma contains a dense chronic inflammatory infiltrate. This is heavily populated by [[lymphocytes]], foamy macrophages (lipid-laden macrophages), and characteristic clusters of plasma cells.
*   **Foreign Body Reaction:** Following ductal rupture, the extravasated lipid material triggers a granulomatous response with multinucleated giant cells (foreign body type) clustering around needle-like cholesterol clefts.
*   **Fibrosis:** Extensive fibroblastic proliferation and collagen deposition eventually replace the inflammatory infiltrate, forming a dense fibrotic scar.

#### 6. Differential Diagnosis
It is crucial to distinguish this benign lesion from malignant disease, as they share many clinical and radiological similarities.

| Feature | Mammary Duct Ectasia | Invasive Breast Carcinoma |
| :--- | :--- | :--- |
| **Pathogenesis** | Inflammatory process triggered by duct rupture | Neoplastic proliferation and tissue invasion |
| **Nipple Discharge** | Cheesy, thick, often green/brown | Typically serous or bloody |
| **Microscopy** | Foamy macrophages, plasma cells, cholesterol clefts | Anaplastic cells, mitotic figures, desmoplastic stroma |
| **Pain** | Often painful and tender | Usually presents as a painless breast lump |

#### 7. Mnemonic for Quick Recall
Remember the key features of this disease using the mnemonic **ECTASIA**:
*   **E**lderly (Perimenopausal/postmenopausal demographic)
*   **C**heesy nipple discharge
*   **T**hickened and dilated subareolar ducts
*   **A**reolar mass (mimics cancer)
*   **S**moking associated
*   **I**nversion of the nipple
*   **A**trophic or destroyed ductal epithelium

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
