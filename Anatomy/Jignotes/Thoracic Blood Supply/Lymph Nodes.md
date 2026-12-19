---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 483
---

# Lymph Nodes

### Histology of the Lymph Node
A [[lymph node]] is a small, kidney-shaped, encapsulated secondary lymphoid organ that filters [[lymph]] and serves as a site for antigenic recognition and activation of [[lymphocytes]]. 

> [!warning] Diagram Alert
> Cross-section of a lymph node showing the capsule, subcapsular sinus, cortex with lymphoid follicles, paracortex, and medulla with medullary cords and sinuses

#### General Architecture
The lymph node is enclosed by a dense connective tissue capsule that sends trabeculae into the interior, providing structural support. The parenchyma is divided into three main zones:

| Zone | Histological Features | Major Cell Types |
| :--- | :--- | :--- |
| **Cortex** (Outer) | Contains lymphatic nodules (follicles). Upon antigenic stimulation, these develop a lighter-staining germinal center surrounded by a darker mantle zone. | [[B lymphocytes]], follicular dendritic cells, [[macrophages]]. |
| **Paracortex** (Deep) | The region between the nodular cortex and the medulla. Contains specialized high endothelial venules (HEVs) for lymphocyte entry from the blood. | [[T lymphocytes]] (Thymus-dependent zone), antigen-presenting cells. |
| **Medulla** (Inner) | Consists of anastomosing medullary cords separated by wide, irregular spaces called medullary sinuses. | Plasma cells, mature B lymphocytes, macrophages. |

#### Lymphatic Flow
Lymph flows through a highly organized sinus system lined by discontinuous endothelium and reticular cells:
1. **Afferent lymphatic vessels** pierce the convex surface of the capsule.
2. Lymph enters the **subcapsular sinus** (marginal sinus).
3. It flows into the **trabecular sinuses** that run alongside the trabeculae.
4. It empties into the **medullary sinuses**.
5. Filtered lymph exits through a single **efferent lymphatic vessel** at the concave hilum.

---

### Lymph Nodes of the Thorax
In the context of the thoracic region, the lymphatic drainage is highly specialized, draining the thoracic wall, the [[breast]], and the intrathoracic viscera (lungs, heart, mediastinum).

#### 1. Parietal (Thoracic Wall) Lymph Nodes
These nodes drain the musculoskeletal wall of the thorax and the overlying tissues.

*   **Parasternal nodes (Internal Mammary Nodes):** Located along the [[internal thoracic artery]] and vein. They drain the medial portions of the mammary gland, the anterior abdominal wall above the umbilicus, and the anterior thoracic wall.
*   **Intercostal nodes:** Situated in the posterior parts of the intercostal spaces near the heads and necks of the ribs. They drain the posterolateral chest wall and posterior breast.
*   **Diaphragmatic nodes (Phrenic Nodes):** Located on the superior (thoracic) surface of the respiratory diaphragm. They communicate with nodes of the upper abdomen and drain the diaphragm and lower pleura.

#### 2. Visceral (Mediastinal) Lymph Nodes
These nodes drain the thoracic viscera and are grouped according to their location within the [[mediastinum]].

| Node Group | Anatomical Location | Areas Drained |
| :--- | :--- | :--- |
| **Anterior mediastinal nodes** | Anterior to the brachiocephalic veins and aortic arch. | [[Thymus]], anterior [[pericardium]], anterior heart. |
| **Posterior mediastinal nodes** | Along the descending thoracic aorta and esophagus. | Esophagus, posterior pericardium, posterior diaphragm. |
| **Tracheobronchial nodes** | Form a continuum along the [[trachea]] and [[bronchial tree]]. | Lungs, bronchi, trachea, heart. |

#### Detailed Pathway of the Tracheobronchial Lymph Nodes
The drainage of the lungs follows a sequential, centripetal pathway towards the venous system:
1. **Pulmonary nodes:** Located within the lung parenchyma along the lobar bronchi.
2. **Bronchopulmonary nodes (Hilar nodes):** Located at the hilum of each lung.
3. **Inferior tracheobronchial nodes (Subcarinal nodes):** Located below the [[carina]] (bifurcation of the trachea).
4. **Superior tracheobronchial nodes:** Located in the angles between the trachea and the main bronchi.
5. **Paratracheal nodes:** Ascend alongside the trachea in the superior mediastinum.

#### Final Lymphatic Trunks of the Thorax
Efferent vessels from the parasternal, intercostal, and mediastinal nodes converge to form the **bronchomediastinal trunk** on each side. 
*   The **Right Bronchomediastinal Trunk** typically drains into the right lymphatic duct (or directly into the right jugulosubclavian junction).
*   The **Left Bronchomediastinal Trunk** typically drains into the [[thoracic duct]] (or directly into the left jugulosubclavian junction).

---

### Mnemonic for Axillary Lymph Nodes (Draining the Thorax/Breast)
To remember the five groups of axillary lymph nodes that receive 75% of the lymphatic drainage from the breast and anterior thoracic wall:
**A**ll **P**hysicians **L**ove **C**aring **A**natomists
*   **A**nterior (Pectoral nodes)
*   **P**osterior (Subscapular nodes)
*   **L**ateral (Humeral nodes)
*   **C**entral (in axillary fat)
*   **A**pical (Subclavian nodes)

---

### Clinical Anatomy and Applied Pathology

*   **[[Lymphadenitis]]:** Inflammation of the lymph node due to bacterial or viral infections. The nodes become enlarged, painful, and tender (e.g., secondary to upper respiratory infections).
*   **[[Metastasis]] in Thoracic Cancers:** Carcinoma of the breast frequently metastasizes to the axillary lymph nodes and parasternal nodes. Lung cancers (bronchogenic carcinoma) metastasize sequentially through the tracheobronchial nodes, making the evaluation of hilar nodes and paratracheal nodes critical for tumor staging (TNM classification).
*   **Virchow's node:** Enlargement of the left supraclavicular lymph nodes due to metastasis from gastrointestinal or thoracic malignancies that spread via the thoracic duct (Troisier's sign).
*   **[[Lymphoma]]:** A primary malignancy of the lymphoid tissue characterized by painless, progressive enlargement of the lymph nodes. In Hodgkin's lymphoma, neoplastic cells efface the normal node architecture.
*   **Chylothorax:** Accumulation of chyle (lipid-rich lymph) in the pleural cavity resulting from trauma, surgical injury, or malignant obstruction of the thoracic duct within the posterior mediastinum.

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
