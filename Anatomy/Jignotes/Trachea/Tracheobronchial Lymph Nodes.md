---
status: pending
tags: []
subject: Anatomy
topic: Trachea
up: 490
---

# Tracheobronchial Lymph Nodes

### Anatomy and Topography
The tracheobronchial lymph nodes form a continuous and critical chain of lymphatic tissue situated within the [[middle mediastinum]] and [[superior mediastinum]]. They are primarily clustered around the bifurcation of the trachea (the carina of trachea) and the adjacent primary bronchi. 

Based on their precise anatomical location relative to the tracheal bifurcation, they are subdivided into two major groups (which correspond to specific stations in the IASLC lung cancer staging system):

*   **Superior tracheobronchial lymph nodes (Lower Paratracheal Nodes):** 
    *   Located on either side of the lower trachea, just superior to the tracheobronchial angle formed by the primary bronchi.
    *   Clinically mapped as **Station 4R** (right) and **Station 4L** (left).
*   **Inferior tracheobronchial lymph nodes (Subcarinal Nodes):**
    *   Located directly within the subcarinal angle, immediately inferior to the tracheal bifurcation.
    *   Clinically mapped as **Station 7**.

### Lymphatic Flow Pathway
> [!warning] Diagram Alert
> flowchart showing the stepwise centripetal lymphatic drainage from the lung parenchyma to the venous system via the tracheobronchial nodes

Lymphatic drainage of the respiratory tract follows a sequential, centripetal pattern from the deeper lung parenchyma upwards towards the systemic venous system. The pathway proceeds as follows:
1.  **Pulmonary lymph nodes** (within the lung parenchyma along segmental bronchi)
2.  **Bronchopulmonary lymph nodes** (located at the lung hilum / Stations 10 & 11)
3.  **Inferior tracheobronchial lymph nodes** and **Superior tracheobronchial lymph nodes** (Stations 7 and 4)
4.  **Upper paratracheal lymph nodes** (Station 2)
5.  **Bronchomediastinal trunks** (Right and Left)
6.  **Systemic venous circulation** (via the right lymphatic duct on the right, or the [[thoracic duct]] on the left, at the junction of the internal jugular and subclavian veins).

### Afferent and Efferent Connections
| Lymphatic Feature | Anatomical Description |
| :--- | :--- |
| **Afferents (Input)** | Receive lymphatic fluid directly from the lungs, bronchi, thoracic part of the trachea, visceral pleura, and the [[heart]]. |
| **Efferents (Output)** | Send lymphatic fluid upwards along the trachea to the paratracheal lymph nodes. These efferents eventually merge with vessels from the parasternal lymph nodes and brachiocephalic lymph nodes to form the bronchomediastinal trunks. |

### Clinical Anatomy and Significance

*   **Metastasis of Bronchogenic Carcinoma:** The tracheobronchial lymph nodes are prime sites for the metastatic spread of lung cancer. Tumor staging and prognosis heavily rely on identifying the involvement of these specific node stations.
*   **Carinal Distortion:** Because the inferior tracheobronchial lymph nodes sit directly beneath the carina of trachea, their enlargement (due to malignancy, [[tuberculosis]], or [[lymphoma]]) can push the bronchi upward and outward, widening the carinal angle. This anatomical distortion is a classic sign visible during [[bronchoscopy]].
*   **Mediastinal Syndrome:** Severe enlargement of these nodes can compress adjacent mediastinal structures, leading to:
    *   Compression of the left recurrent laryngeal nerve (as it hooks around the aortic arch), causing dysphonia (hoarseness of voice).
    *   Compression of the esophagus, causing [[dysphagia]] (difficulty swallowing).
*   **Diagnostic Biopsy Techniques:**
    *   **Mediastinoscopy:** A surgical procedure utilizing a transverse incision at the suprasternal notch to directly visualize and biopsy the paratracheal lymph nodes and superior tracheobronchial lymph nodes (Stations 2 and 4).
    *   **Endobronchial Ultrasound (EBUS):** An advanced endoscopic technique used for real-time, ultrasound-guided fine-needle aspiration of the subcarinal lymph nodes (Station 7) and other hilar stations directly through the tracheal or bronchial walls.

### Mnemonic
To easily remember the sequential flow of lymphatic drainage from the lungs to the venous system:
**P**lease **B**ring **T**he **P**atient **B**ack!
*   **P**ulmonary nodes
*   **B**ronchopulmonary (hilar) nodes
*   **T**racheobronchial nodes
*   **P**aratracheal nodes
*   **B**ronchomediastinal trunk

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
