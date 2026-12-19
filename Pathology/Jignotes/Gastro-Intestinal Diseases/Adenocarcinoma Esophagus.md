---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 573
---

# Adenocarcinoma Esophagus

### Epidemiology and Incidence
*   [[Adenocarcinoma]] of the esophagus traditionally constituted less than 10% of primary [[Alcohol - Acute and Chronic|esophageal cancer]] cases, but its incidence is dramatically on the rise in Western countries.
*   This rising incidence is strongly linked to the rampancy of obesity, which increases the risk of [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD).
*   It predominantly occurs in males (more commonly affected than females) and typically presents in the 4th to 6th decades of life (over 50 years of age).

### Etiopathogenesis and Risk Factors
The development of esophageal adenocarcinoma is a classic example of chronic irritation leading to metaplasia, dysplasia, and eventually carcinoma. 

1.  **Chronic Irritation:** Prolonged and recurrent GERD causes chronic acid injury to the squamous epithelial lining of the lower segment of the esophagus.
2.  **Metaplasia ([[Barrett's esophagus]]):** In response to the sustained low pH environment, the normal squamous epithelium is replaced by a metaplastic columnar epithelium of the intestinal type (containing goblet cells). This metaplastic change shows greater resistance to acid injury but dramatically increases cancer risk (30–40 fold increased risk).
3.  **Dysplasia:** Over time, these metaplastic cells can become dysplastic, progressing from low-grade to high-grade dysplasia.
4.  **Malignant Transformation:** High-grade dysplasia eventually breaches the basement membrane, resulting in invasive adenocarcinoma.

> [!warning] Diagram Alert
> flowchart showing the sequence of normal squamous epithelium to GERD to Barretts esophagus to dysplasia to invasive adenocarcinoma

> **Mnemonic for Risk Factors of Esophageal Adenocarcinoma: "BAD"**
> *   **B** - Barrett's esophagus
> *   **A** - Acid reflux (GERD)
> *   **D** - Diet and Obesity

### Clinical Features
Patients generally present late in the disease course, leading to a poor overall prognosis.
*   **Progressive [[dysphagia]]:** Difficulty swallowing that starts with solid foods and progressively worsens to include liquids.
*   **Odynophagia:** Painful swallowing.
*   **Constitutional Symptoms:** Significant weight loss, anorexia, and cachexia.
*   **Bleeding:** Tumour ulceration can cause hemorrhage, leading to [[hematemesis]] or chronic [[iron deficiency anemia]].
*   **Other Symptoms:** Chest pain, retrosternal discomfort, and vomiting.

### Morphologic Features
#### Gross Pathology
*   **Location:** Most commonly located in the lower third of the esophagus and the gastroesophageal junction (cardia).
*   **Appearance:** Early lesions may appear as red, velvety mucosa with raised patches on a background of Barrett's esophagus. Advanced tumors typically present as nodular, elevated masses. 
*   **Growth Patterns:**
    *   *Polypoid/Fungating type (60%):* Cauliflower-like friable mass protruding into the lumen.
    *   *Ulcerating type (25%):* Necrotic ulcer with everted edges.
    *   *Diffuse infiltrating type (15%):* Annular, stenosing narrowing of the lumen due to deep wall infiltration.

#### Microscopic Pathology
*   Most are mucin-producing glandular tumours.
*   **Histologic Patterns:**
    *   *Intestinal type:* The most common pattern. Tumour cells form well-defined glands similar to colonic adenocarcinoma or [[gastric adenocarcinoma]], with apical mucin vacuoles.
    *   *Adenosquamous type:* An irregular admixture of adenocarcinoma and [[squamous cell carcinoma]] components.
    *   *Adenoid cystic type:* An uncommon variant showing a cribriform ("Swiss-cheese") pattern.
*   **Diagnostic Check:** It must be distinguished from adenocarcinoma of the gastric cardia. This is achieved by identifying normal esophageal mucosa on both the distal and proximal margins of the tumour.

### Spread and Metastasis
Esophageal adenocarcinoma spreads rapidly and unpredictably because the esophagus lacks a serosal layer and has an extensive lymphatic network.
*   **Direct Spread:** The tumour penetrates the muscularis propria and invades surrounding mediastinal structures.
*   **Lymphatic Spread:** Because it arises in the lower 1/3 of the esophagus, it primarily metastasizes to the celiac lymph nodes and gastric lymph nodes.
*   **Hematogenous Spread:** Early visceral metastasis to the liver, [[Anantomical development of lungs|lungs]], and kidneys is frequent.

### Prognosis
*   Overall prognosis is very poor because the disease is usually discovered at an advanced stage.
*   Superficial lesions (where the carcinoma is limited to the mucosa and submucosa) have a much better prognosis and longer survival rates compared to advanced lesions infiltrating the muscularis propria.

### Comparison Table: Esophageal Carcinomas

| Feature | Adenocarcinoma | Squamous Cell Carcinoma |
| :--- | :--- | :--- |
| **Most Common Location** | Lower one-third of the esophagus | Middle one-third of the esophagus |
| **Key Risk Factors** | GERD, Barrett's esophagus, Obesity | Alcohol, tobacco, [[Achalasia Cardia\|Achalasia]], hot beverages, Plummer-Vinson syndrome |
| **Precursor Lesion** | Barrett's esophagus | Squamous dysplasia |
| **Microscopic Hallmark** | Gland formation, mucin production | Keratin pearls, intercellular bridges |
| **Lymph Node Spread** | Celiac lymph nodes, Gastric lymph nodes | Mediastinal lymph nodes, Tracheobronchial lymph nodes |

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
