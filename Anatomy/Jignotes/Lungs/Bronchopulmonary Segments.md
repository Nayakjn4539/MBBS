---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 505
---

# Bronchopulmonary Segments

### Bronchopulmonary Segments (BPS)

A bronchopulmonary segment is a structurally separate, functionally independent, and surgically dissectible unit of lung tissue. The lungs are subdivided into these units to maximize the efficiency of gas exchange and limit the spread of localized disease.

#### Morphological Features
*   **Shape:** Each segment is **pyramidal** in shape.
*   **Orientation:** The *apex* of the pyramid is directed towards the root (hilum) of the lung, while the *base* is directed outwards towards the periphery (visceral pleural surface).
*   **Aeration:** Each segment is aerated by its own individual Tertiary bronchus (also known as a segmental bronchus).
*   **Connective Tissue Septa:** Adjacent bronchopulmonary segments are separated from one another by fine connective tissue septa that are continuous with the visceral pleura.

#### Neurovascular Arrangements
The neurovascular supply of a bronchopulmonary segment defines its surgical boundaries. 

*   **Arterial Supply (Intrasegmental):** The branches of the Pulmonary artery rigidly accompany the segmental bronchi. The artery lies *dorsolateral* to the bronchus within the segment. Because each segment receives its own dedicated artery, the arterial supply is strictly intrasegmental. 
*   **Venous Drainage (Intersegmental):** The tributaries of the Pulmonary vein *do not* accompany the bronchi. Instead, they run in the connective tissue septa separating adjacent segments (intersegmental planes). 
*   *Note:* Because a single intersegmental vein drains blood from multiple adjacent segments, a bronchopulmonary segment is **NOT** considered a true "bronchovascular" segment.
*   **Nerves and Lymphatics:** Each segment possesses its own autonomic nerve fibers and lymphatic vessels.

> [!warning] Diagram Alert
> A pyramidal shaped bronchopulmonary segment showing the centrally located tertiary bronchus and pulmonary artery, with pulmonary veins situated in the surrounding intersegmental connective tissue

#### Nomenclature and Classification of Segments
There are typically **10 segments in the right lung** and **10 segments in the left lung**. However, in the left lung, some segments frequently fuse sharing a common bronchial stem. 

| Lobe | Right Lung Segments | Left Lung Segments |
| :--- | :--- | :--- |
| **Superior (Upper) Lobe** | 1. Apical (S1) <br>2. Posterior (S2) <br>3. Anterior (S3) | **Upper Division:**<br>1. Apical (S1) & 2. Posterior (S2) *(often fused as Apicoposterior S1+S2)* <br>3. Anterior (S3) <br><br>**Lower (Lingular) Division:**<br>4. Superior lingular (S4) <br>5. Inferior lingular (S5) |
| **Middle Lobe** | 4. Lateral (S4) <br>5. Medial (S5) | *Absent (Represented by Lingula in the Left Lung)* |
| **Inferior (Lower) Lobe** | 6. Superior/Apical (S6) <br>7. Medial basal (S7) <br>8. Anterior basal (S8) <br>9. Lateral basal (S9) <br>10. Posterior basal (S10) | 6. Superior/Apical (S6) <br>7. Medial basal (S7) & 8. Anterior basal (S8) *(often fused as Anteromedial basal S7+S8)* <br>9. Lateral basal (S9) <br>10. Posterior basal (S10) |

> **Mnemonic for Right Lung Bronchopulmonary Segments:**
> **A** **P**ALM **S**eed **M**akes **A**nother **L**ittle **P**alm
> *   **A**pical, **P**osterior, **A**nterior, **L**ateral, **M**edial
> *   **S**uperior
> *   **M**edial basal, **A**nterior basal, **L**ateral basal, **P**osterior basal

#### Clinical Anatomy & Applied Aspects

*   **Segmental resection (Segmentectomy):** Because each segment has its own bronchus and arterial supply, a diseased segment can be removed surgically without sacrificing the entire lung. During this procedure, the surgeon works along the intersegmental planes containing the pulmonary veins to safely isolate the diseased unit.
*   **Restriction of Infection:** Infections (like pneumonia or localized abscesses) are usually restricted to a single bronchopulmonary segment due to the connective tissue barriers. However, aggressive pathologies like tuberculosis or bronchogenic carcinoma may cross these barriers into adjacent segments.
*   **Aspiration and Dependent Segments:** The right principal bronchus is wider, shorter, and more vertical than the left, making it the most common site for aspirated foreign bodies. Gravity dictates where fluid or foreign bodies will lodge depending on the patient's position:
    *   *Supine Position:* The **superior (apical) segment of the right lower lobe** is the most dependent segment. It is the most common site for aspiration pneumonia in bedridden patients.
    *   *Sitting/Standing Position:* The **posterior basal segment of the right lower lobe** is the most dependent segment.
*   **Postural Drainage:** A clinical technique utilizing gravity to aid in the clearance of excessive respiratory secretions. A solid understanding of the anatomical orientation of each segmental bronchus is crucial for positioning the patient correctly to drain specific affected segments.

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
