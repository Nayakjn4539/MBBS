---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 574
---

# Squamous Cell Carcinoma Esophagus

[[Squamous cell carcinoma]] is a malignant proliferation of squamous cells that arises from the epithelial lining of the esophagus. It represents the most common type of [[Alcohol - Acute and Chronic|esophageal cancer]] worldwide, comprising up to 90% of primary esophageal malignancies.

### Epidemiology
*   **Age and Gender:** Typically presents in older individuals, peaking in the 6th to 7th decades of life (age > 50 years). It exhibits a strong male preponderance.
*   **Geography:** Very frequent in developing countries and certain Asian nations, reflecting varied dietary habits and environmental exposures. 

### Etiology and Risk Factors
The pathogenesis of squamous cell carcinoma of the esophagus is multifactorial, strongly linked to lifestyle, dietary habits, and chronic mucosal irritation.

*Mnemonic to remember risk factors:* **ABCDEF**
*   **A**lcohol and **A**chalasia
*   **B**etel nut chewing and **B**everages (very hot tea)
*   **C**austic strictures (lye ingestion)
*   **D**ietary deficiencies (vitamins A, C, and trace elements) and Diet high in nitrosamines
*   **E**sophageal webs (part of Plummer-Vinson syndrome)
*   **F**ungal toxins (Aflatoxins)

**Strong Associations:**
*   **Tobacco and Alcohol:** Heavy smoking and chronic alcohol consumption are the most significant risk factors.
*   **Viral Infection:** [[Human Papilloma Virus|Human papillomavirus]] (HPV), specifically high-risk types 16, 18, and 33.

**Weak or Secondary Associations:**
*   [[Achalasia cardia]] (delayed emptying causes chronic irritation).
*   Plummer-Vinson syndrome (characterized by esophageal web, severe iron deficiency anemia, and atrophic glossitis).
*   Dietary intake of foods contaminated with fungus (aflatoxins), highly spiced foods, or silica.

### Pathogenesis & Molecular Genetics
Constant exposure of the esophageal mucosa to irritants leads to repetitive injury, triggering reactive epithelial changes. Over time, these progress from simple hyperplasia to dysplasia, and eventually to carcinoma in situ and invasive carcinoma. At the molecular level, mutations and abnormalities in the p53 tumor suppressor gene are found in a vast majority of cases, commonly linked to tobacco and alcohol use. 

### Anatomical Distribution
Tumors can arise anywhere along the length of the esophagus, but they preferentially locate at the three natural areas of esophageal constriction:
1.  **Middle third:** ~50% of cases (Most common).
2.  **Lower third:** ~30% of cases.
3.  **Upper third:** ~20% of cases.

### Morphology

> [!warning] Diagram Alert
> Illustration showing the three gross patterns of esophageal squamous cell carcinoma: polypoid/fungating (exophytic mass), ulcerating (with rolled edges), and diffuse infiltrating (annular constriction).

#### Gross Features
The tumor primarily presents in three distinct macroscopic patterns:
*   **Polypoid (Fungating) Type (60%):** The most common presentation. Appears as a cauliflower-like, friable, exophytic mass protruding into the esophageal lumen.
*   **Ulcerating Type (25%):** Presents as a necrotic ulcer with raised, indurated, and everted or rolled edges. 
*   **Diffuse Infiltrating Type (15%):** Appears as an annular, stenosing mass that infiltrates the esophageal wall, causing severe circumferential narrowing of the lumen.

#### Microscopic Features
*   The lesions range from well-differentiated keratinizing carcinomas to highly undifferentiated (anaplastic) tumors.
*   **Well-differentiated lesions:** Exhibit distinct squamous differentiation, displaying obvious intercellular bridges (prickle cells) and abundant keratin pearls.
*   **Surrounding Tissue:** The adjacent non-neoplastic mucosa often exhibits varying degrees of epithelial dysplasia or carcinoma in situ.
*   **Special Variant:** Verrucous squamous cell carcinoma is a rare, exophytic, and extremely slow-growing variant that shows a high degree of differentiation.

### Clinical Features
Patients generally remain asymptomatic until the disease is significantly advanced, resulting in a poor overall prognosis.
*   **Progressive Dysphagia:** The hallmark symptom. It typically begins with difficulty swallowing solids and gradually progresses to liquids.
*   **Odynophagia and Chest Pain:** Painful swallowing or retrosternal discomfort.
*   **Constitutional Symptoms:** Profound weight loss, anorexia, and cachexia.
*   **Bleeding:** [[Hematemesis]] resulting from tumor ulceration, which may lead to secondary [[iron deficiency anemia]].

**Symptoms due to local invasion:**
*   **Hoarseness of voice:** Results from direct invasion and paralysis of the recurrent laryngeal nerve.
*   **Chronic Cough / Aspiration:** Due to invasion into the [[trachea]] or formation of a tracheo-oesophageal fistula.
*   **Diaphragmatic paralysis:** Results from infiltration of the phrenic nerve.

### Tumor Spread and Metastasis
Because the esophagus lacks a serosal layer, direct infiltration into adjacent mediastinal structures occurs rapidly.

| Route of Spread | Key Features and Target Organs |
| :--- | :--- |
| **Direct Spread** | Tumor breaches the muscularis propria and invades the mediastinum, trachea, [[larynx]], pleura, and aorta. |
| **Lymphatic Spread** | Dictated by the anatomical level of the primary tumor:<br>• **Upper 1/3:** Spreads to cervical lymph nodes<br>• **Middle 1/3:** Spreads to mediastinal lymph nodes or tracheobronchial lymph nodes<br>• **Lower 1/3:** Spreads to celiac lymph nodes and gastric lymph nodes |
| **Hematogenous Spread** | Visceral metastasis occurs frequently and early in advanced stages, primarily affecting the liver, [[Anantomical development of lungs\|lungs]], kidneys, and bone. |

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
