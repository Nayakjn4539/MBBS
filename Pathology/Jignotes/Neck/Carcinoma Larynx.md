---
status: pending
tags: []
subject: Pathology
topic: Neck
up: 554
---

# Carcinoma Larynx

### Definition & Epidemiology

Carcinoma of the larynx is a malignant neoplasm that predominantly arises from the epithelial lining of the vocal cords. In an overwhelming 99% of cases, the histological type is a [[squamous cell carcinoma]], with [[adenocarcinoma]] and sarcoma being exceptionally rare occurrences. 

Demographically, this malignancy predominantly affects males who are beyond their fourth decade of life.

### Etiology & Risk Factors

The pathogenesis of laryngeal carcinoma is strongly linked to long-term exposure to environmental irritants and toxins. The primary risk factors include:

*   **Heavy smoking:** The use of cigarettes, cigars, or pipes is a major contributor.
*   **Excessive alcohol consumption:** Works synergistically with tobacco to increase cancer risk.
*   **Radiation exposure**.
*   **Asbestos exposure**.
*   **Pre-existing benign lesions:** Rarely, the carcinoma can arise from a pre-existing laryngeal papilloma, which is a benign tumor associated with [[Human Papilloma Virus|human papillomavirus]] infection (specifically HPV 6 and HPV 11).

> **Mnemonic for Risk Factors of Laryngeal Carcinoma: SARA**
> *   **S**moking (Tobacco)
> *   **A**lcohol
> *   **R**adiation
> *   **A**sbestos / **A**nomalies like laryngeal papilloma 

### Anatomic Classification

> [!warning] Diagram Alert
> cross-section of the larynx demonstrating the anatomical zones and common tumor locations: supraglottic, glottic, subglottic, marginal zone, and laryngopharynx

Based on the precise anatomical location within the [[larynx]], these tumors are classified into five major subtypes:

| Classification | Anatomical Structures Involved | Key Characteristics |
| :--- | :--- | :--- |
| **Glottic carcinoma** | Region of the true vocal cords, as well as the anterior and posterior commissures. | This is the *most common* location for laryngeal cancer. Because it affects the vocal cords directly, it presents very early with vocal changes. |
| **Supraglottic carcinoma** | Involves the laryngeal ventricles and the arytenoid cartilages. | Tends to be discovered later than glottic tumors due to later onset of symptoms. |
| **Subglottic carcinoma** | Arises in the walls of the subglottis. | Often remains clinically silent until it reaches an advanced stage. |
| **Marginal zone carcinoma** | Involves the tip of the [[epiglottis]] and the aryepiglottic folds. | Rapidly spreads to regional [[lymph nodes]]. |
| **Laryngopharyngeal carcinoma** (Hypopharyngeal) | Arises in the pyriform fossa, postcricoid fossa, and the posterior pharyngeal wall. | Typically carries a poorer prognosis due to delayed presentation. |

### Clinical Features

The clinical presentation depends largely on the anatomical location and the size of the tumor. 

1.  **[[Foreign body aspiration, Tracheostomy and Hoarseness#Hoarseness|Hoarseness]]:** This is the most common presenting symptom. It is an early and prominent feature, especially in tumors arising directly on the true vocal cords (glottic type).
2.  **Cough:** Patients frequently present with a persistent, irritative cough.
3.  **[[Stridor]]:** An inspiratory wheezing sound that occurs due to significant narrowing and obstruction of the upper airway as the tumor mass expands.

### Morphology

*   **Gross Appearance:** The tumor typically originates as a small, roughened area on the laryngeal mucosa that eventually grows into an exophytic, fungating, or deeply ulcerating mass.
*   **Microscopic Appearance:** As previously noted, 99% of these tumors are squamous cell carcinoma. Histopathologically, they exhibit malignant squamous cells that may range from well-differentiated (forming keratin pearls and displaying intercellular bridges) to poorly differentiated anaplastic cells.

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
