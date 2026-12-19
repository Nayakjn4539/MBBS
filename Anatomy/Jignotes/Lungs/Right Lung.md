---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 494
---

# Right Lung

### Gross Anatomy and Physical Features
The right lung is a vital, spongy, and highly elastic respiratory organ situated within the right pleural cavity of the thoracic cage. It acts as a primary site for gaseous exchange.

*   **Size and Weight:** It is larger and heavier than the [[left lung]], weighing approximately 700 g (about 50 to 100 g heavier than the left). 
*   **Shape:** It is conical in shape, featuring a blunt apex extending into the root of the neck, and a broad, concave base resting on the right dome of diaphragm. 
*   **Dimensions:** It is shorter and broader than the left lung because the [[liver]] pushes the respiratory diaphragm higher on the right side.
*   **Borders:** It has three borders: anterior, posterior, and inferior. The anterior border is straight, lacking the [[cardiac notch]] and lingula that characterize the left lung. 

### Lobes and Fissures
The right lung is uniquely divided into three lobes by two distinct fissures. 

**Fissures**
*   **[[Oblique Fissure]]:** Cuts through the whole thickness of the lung (except at the hilum) and separates the inferior lobe from the superior and middle lobes.
*   **[[Horizontal Fissure]]:** Separates the superior lobe from the middle lobe. This fissure is visible on a frontal chest radiograph.

**Lobes**
1.  **Superior Lobe:** Lies anterosuperior to the oblique fissure and superior to the horizontal fissure. Its apex projects into the root of the neck.
2.  **Middle Lobe:** A smaller, wedge-shaped lobe located between the horizontal and oblique fissures. It forms the inferior part of the anterior border and the anterior part of the costal surface.
3.  **Inferior Lobe:** The largest lobe, lying posterior and inferior to the oblique fissure. It forms the vast majority of the diaphragmatic surface (base) and posterior border.

> [!warning] Diagram Alert
> Lateral and medial views of the right lung demonstrating the superior, middle, and inferior lobes along with the oblique and horizontal fissures

### Mediastinal Surface and Impressions
The medial surface of the right lung is divided into a vertebral part and a mediastinal part. The mediastinal surface bears impressions of surrounding cardiovascular and anatomical structures.

| Structure | Impression / Relation |
| :--- | :--- |
| **[[Right Atrium]]** & **Right Auricle** | Forms the shallow cardiac impression anterior and inferior to the hilum. |
| **[[Superior Vena Cava]]** | Forms a vertical groove ascending anterior to the hilum. |
| **[[Inferior Vena Cava]]** | Creates a small impression posteroinferior to the cardiac impression. |
| **[[Azygos Vein]]** | Arches directly superior to the hilum and descends vertically posterior to the hilum. |
| **Esophagus** | Creates a vertical groove posterior to the hilum and pulmonary ligament. |
| **[[Trachea]]** & **Right Vagus Nerve** | Run close to the lung apex superior to the azygos arch but leave minimal impressions. |
| **Right Phrenic Nerve** | Descends vertically anterior to the root of the lung. |

### Root and Hilum of the Right Lung
The [[root of lung]] acts as a pedicle connecting the medial surface to the [[mediastinum]], enveloped by a sleeve of [[pleura]] that extends inferiorly as the [[pulmonary ligament]].

**Arrangement of Structures at the Hilum:**
*   **From Anterior to Posterior:**
    1.  Superior Pulmonary Vein and Inferior Pulmonary Vein.
    2.  Pulmonary Artery (positioned centrally).
    3.  Eparterial Bronchus and Hyparterial Bronchus (with accompanying bronchial vessels and posterior pulmonary plexus).
*   **From Superior to Inferior (Above Downwards):**
    1.  Eparterial Bronchus.
    2.  Pulmonary Artery.
    3.  Hyparterial Bronchus.
    4.  Inferior Pulmonary Vein.

### Bronchial Tree and Bronchopulmonary Segments (BPS)
The trachea bifurcates into right and left main bronchi at the [[carina]]. The **right principal bronchus** is wider, shorter, and more vertical (angle of 25 degrees) than the left. 

It divides into three lobar bronchi, which further branch into 10 **[[bronchopulmonary segments]]**, which are structurally and functionally independent units, each supplied by a segmental bronchus and accompanied by a branch of the pulmonary artery.

**Right Lung Segments (S1 - S10):**

| Lobe | Segment Name & Number |
| :--- | :--- |
| **Superior Lobe** | Apical (S1), Posterior (S2), Anterior (S3) |
| **Middle Lobe** | Lateral (S4), Medial (S5) |
| **Inferior Lobe** | Superior/Apical (S6), Medial basal (S7), Anterior basal (S8), Lateral basal (S9), Posterior basal (S10) |

> **Mnemonic for Right Lung Segments:**
> **A PALM S**eed **M**akes **A**nother **L**ittle **P**alm
> *(**A**pical, **P**osterior, **A**nterior, **L**ateral, **M**edial, **S**uperior, **M**edial basal, **A**nterior basal, **L**ateral basal, **P**osterior basal)*

### Clinical Anatomy and Anomalies
*   **Foreign Body Aspiration:** Because the right main bronchus is wider, shorter, and more in line with the trachea, inhaled foreign bodies are significantly more likely to lodge in the right lung, typically descending into the posterior basal segment of the lower lobe.
*   **Azygos Lobe:** A common congenital variant where the azygos vein courses laterally through the superior lobe, isolating a medial portion of lung tissue called the azygos lobe. It is suspended by a four-layered pleural septum known as the mesoazygos.
*   **[[Pneumonia]] & Auscultation:** The middle lobe of the right lung is uniquely auscultated on the anterior chest between the 4th and 6th ribs. The superior segment of the lower lobe (S6) is the most dependent segment in the supine position, making it a highly susceptible site for [[aspiration pneumonia]] and fluid accumulation.
*   **Postural Drainage:** Positioning a patient on their left side allows gravity to drain secretions from the right bronchial tree toward the carina, stimulating the cough reflex.
*   **Segmental Resection:** Because bronchopulmonary segments are anatomically discrete and supplied by individual segmental bronchi and arteries, surgeons can perform localized resections (removing an infected or neoplastic segment) while preserving adjacent, healthy lung parenchyma.

> [!warning] Diagram Alert
> Flowchart detailing the branching pattern of the right principal bronchus into lobar and segmental bronchi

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
