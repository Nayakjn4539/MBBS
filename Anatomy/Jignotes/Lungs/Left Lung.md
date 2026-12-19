---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 495
---

# Left Lung

### Gross Features of the Left Lung
The left lung is one of the primary organs of respiration, situated in the left pleural cavity of the thorax. It is conical in shape, spongy in texture, and highly elastic. 
*   **Weight:** It is smaller and lighter than the right lung, weighing approximately 600 g.
*   **Shape:** It is longer and narrower than the right lung to accommodate the heart, which projects predominantly into the left side of the thoracic cavity.
*   **Apex:** Blunt upper end that projects approximately 2.5 cm above the medial one-third of the clavicle into the root of the neck. 
*   **Base:** Semilunar and concave, resting on the left dome of the diaphragm, which separates it from the left lobe of the liver, the fundus of the stomach, and the spleen.
*   **Borders:** 
    *   *Anterior border:* Thin and shorter than the posterior border. It is deeply interrupted by the [[cardiac notch]] below the level of the fourth costal cartilage.
    *   *Posterior border:* Thick, ill-defined, and rests in the paravertebral gutter.
    *   *Inferior border:* Circumscribes the diaphragmatic surface and extends into the costodiaphragmatic recess during inspiration.
*   **Surfaces:** 
    *   *Costal surface:* Convex and extensive, marked by impressions of the ribs and intercostal spaces.
    *   *Medial surface:* Divided into a posterior vertebral part and an anterior mediastinal part, containing the pulmonary hilum.

### Lobes and Fissures
Unlike the right lung, the left lung is divided into only **two lobes** (superior and inferior) by a single continuous **[[oblique fissure]]**.
*   **Oblique Fissure:** Cuts into the whole thickness of the lung except at the hilum. It runs obliquely downwards and forwards, separating the anterosuperiorly placed superior lobe from the posteroinferiorly placed inferior lobe.
*   **Lingula:** A tongue-shaped projection of the superior lobe that extends just below the cardiac notch. It is the morphological equivalent of the middle lobe of the right lung.

> [!warning] Diagram Alert
> mediastinal surface of the left lung showing impressions and hilum structures

### Left Lung vs. Right Lung

| Feature | Left Lung | Right Lung |
| :--- | :--- | :--- |
| **Size & Weight** | Smaller, lighter (~600 g), longer, and narrower | Larger, heavier (~700 g), shorter, and broader |
| **Lobes & Fissures** | 2 lobes (Superior, Inferior); 1 fissure (Oblique) | 3 lobes (Superior, Middle, Inferior); 2 fissures (Oblique, Horizontal) |
| **Anterior Border** | Deeply interrupted by the cardiac notch | Straight and uninterrupted |
| **Cardiac Impression** | Deep and prominent | Shallow |
| **Lingula** | Present | Absent |

**Mnemonic to remember lung lobes and heart valves:**
*LAB RAT* 
**L**eft **A**trium **B**icuspid (and the **Left lung is Bi-lobed**).
**R**ight **A**trium **T**ricuspid (and the **Right lung is Tri-lobed**).
*Also, simply remember: "The Lingula is on the Left."*

### Mediastinal Impressions
The mediastinal surface of the left lung features several distinct indentations caused by adjacent cardiovascular and visceral structures:
*   **Cardiac impression:** Deep hollow for the left ventricle and left auricle.
*   **Arterial impressions:** 
    *   Arch of the aorta (arching superior to the lung root).
    *   Descending thoracic aorta (running vertically posterior to the lung root).
    *   Left subclavian artery and left common carotid artery (ascending from the aortic arch).
*   **Venous impressions:** Left brachiocephalic vein.
*   **Other structures:** Trachea, esophagus (lower part), thoracic duct, left vagus nerve, left phrenic nerve, and left recurrent laryngeal nerve.

### Root of the Left Lung
The root connects the medial surface of the lung to the mediastinum. The structures entering and leaving the left lung at the hilum are arranged as follows:
*   **Superior to Inferior:**
    1.  Left pulmonary artery (most superior, often termed *eparterial* in position on the left before branching).
    2.  Left principal (main) bronchus (hyparterial position).
    3.  Left inferior pulmonary vein (most inferior).
*   **Anterior to Posterior:**
    1.  Left superior pulmonary vein (most anterior).
    2.  Left pulmonary artery.
    3.  Left principal bronchus (most posterior).

### Bronchopulmonary Segments of the Left Lung
The left main bronchus divides into superior and inferior lobar bronchi, which further divide into functionally independent bronchopulmonary segments.

| Lobe | Bronchopulmonary Segment | Segment Number |
| :--- | :--- | :--- |
| **Superior Lobe** | Apical | S1 (Often fused with S2 as Apicoposterior S1+2) |
| | Posterior | S2 |
| | Anterior | S3 |
| | Superior lingular | S4 |
| | Inferior lingular | S5 |
| **Inferior Lobe** | Superior (Apical) | S6 |
| | Medial basal | S7 (Often fused with S8 as Anteromedial basal S7+8) |
| | Anterior basal | S8 |
| | Lateral basal | S9 |
| | Posterior basal | S10 |

### Blood Supply and Lymphatic Drainage
*   **Arterial Supply:** The pulmonary tissue and bronchial tree of the left lung are supplied by **two left bronchial arteries**, which arise directly from the descending thoracic aorta (the upper opposite T5 and the lower just below the left bronchus).
*   **Venous Drainage:** The left bronchial veins drain primarily into the accessory hemiazygos vein or directly into the hemiazygos vein.
*   **Lymphatics:** Lymph from the left lung drains through the superficial and deep lymphatic plexuses into the bronchopulmonary (hilar) lymph nodes, proceeding to the tracheobronchial nodes, and eventually emptying into the left bronchomediastinal lymph trunk.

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
