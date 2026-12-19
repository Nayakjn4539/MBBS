---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1167
---
# Epiglottis

### Gross Anatomy and Location
The epiglottis is a flexible, flap-like, leaf-shaped fibrocartilaginous structure situated in the anterior part of the neck. It is positioned behind the root of the tongue and the hyoid bone, and it projects posterosuperiorly over the laryngeal inlet. 

*   **Valleculae:** Two shallow depressions (right and left) situated anterior to the epiglottis, between it and the base of the tongue.
*   **Pre-epiglottic Space:** A wedge-shaped space situated anterior to the base of the epiglottis. It is bounded anteriorly by the thyrohyoid membrane and thyroid cartilage, and posteriorly by the epiglottis itself. It is largely filled with fat.

### Functions
*   **Deglutition (Swallowing):** It acts as a mechanical lid that diverts chewed food and liquids from the oral cavity into the esophagus. 
*   **Airway Protection:** During swallowing, the larynx elevates, and the epiglottis folds downwards and backwards to effectively close the laryngeal inlet, preventing the aspiration of food or foreign bodies into the trachea and lower respiratory tract.

### Ligaments and Attachments
The epiglottis is anchored to surrounding structures by several important ligaments and mucosal folds:
*   **Hyoepiglottic Ligament:** Connects the anterior surface of the epiglottis to the upper border of the hyoid bone.
*   **Thyroepiglottic Ligament:** A strong, narrow ligament band that connects the tapered inferior end (stalk) of the epiglottis to the posterior surface of the thyroid cartilage prominence.
*   **Aryepiglottic Folds:** Folds of mucous membrane extending from the lateral margins of the epiglottis to the arytenoid cartilages, forming the lateral boundaries of the laryngeal inlet.

> [!warning] Diagram Alert
> sagittal section of larynx showing the position of the epiglottis and its ligaments

### Microscopic Anatomy (Histology)
The histological architecture of the epiglottis reflects its dual exposure to the abrasive forces of swallowed food and the delicate respiratory air column.

*   **Cartilaginous Core:** The central core is composed of typical yellow [[elastic cartilage]]. 
    *   The cartilage contains large chondrocytes residing within lacunae, surrounded by a matrix rich in elastic fibers. 
    *   It is enveloped by a perichondrium consisting of an outer fibrous layer and an inner cellular layer.
*   **Lamina Propria:** A highly vascularized connective tissue layer lying beneath the epithelium. It contains numerous mucous and serous glands, which are especially plentiful over the anterior surface of the epiglottis. 

**Epithelial Lining Distribution**
The mucosal lining transitions depending on the friction it encounters during swallowing:

| Epiglottic Region | Epithelial Type |
| :--- | :--- |
| **Anterior (Lingual) Surface** | Nonkeratinized [[stratified squamous epithelium]] |
| **Free Superior Border** | Nonkeratinized stratified squamous epithelium |
| **Upper part of Posterior Surface** | Nonkeratinized stratified squamous epithelium |
| **Lower part of Posterior Surface** | Ciliated pseudostratified columnar (Respiratory) epithelium |

> **Mnemonic for Epiglottic Epithelium:**
> **"A FREE UP"** -> **A**nterior, **FREE** border, and **U**pper **P**osterior surfaces take the heavy hits from food, so they are lined by tough, protective *Squamous* epithelium. 

### Embryological Development
*   The epiglottis develops from the hypobranchial eminence.
*   Specifically, it forms from the mesenchymal proliferation in the floor of the **4th pharyngeal arch**. 
*   *Note:* While the epiglottis develops from the 4th arch, the rest of the laryngeal cartilages (thyroid, cricoid, arytenoid, corniculate, cuneiform) derive from the mesoderm of the 4th and 6th pharyngeal arches.

### Clinical Anatomy
*   **Epiglottitis:** Acute inflammation and swelling of the epiglottis, most commonly caused by *Haemophilus influenzae* type b. It can rapidly cause life-threatening airway obstruction above the level of the vocal folds. 
*   **Choking & Foreign Bodies:** Small objects or food can accidentally be inhaled and become lodged in the vestibule of the larynx or valleculae, blocking the airway. A Heimlich maneuver may be required, or in severe cases, an emergency cricothyrotomy.
*   **Tumor Infiltration:** Carcinoma originating in the supraglottis can perforate the epiglottic cartilage and readily infiltrate the fat-filled pre-epiglottic space, complicating surgical resection margins.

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
