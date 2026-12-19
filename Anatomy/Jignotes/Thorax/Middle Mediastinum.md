---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 457
---

# Middle Mediastinum

### Boundaries and Location

The middle mediastinum is the central and broadest subdivision of the [[inferior mediastinum]]. It is centrally positioned within the thoracic cavity and is primarily defined by the [[pericardium]] and its contents. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Superior** | Imaginary transverse plane passing from the sternal angle to the lower border of the body of the fourth thoracic vertebra (T4). |
| **Inferior** | Respiratory diaphragm. |
| **Anterior** | [[Anterior mediastinum]] (area in front of the pericardium). |
| **Posterior** | [[Posterior mediastinum]] (area behind the pericardium). |
| **Lateral** | Right and left mediastinal parietal pleura. |

> [!warning] Diagram Alert
> A sagittal and transverse section of the thoracic cavity illustrating the subdivisions of the mediastinum, specifically highlighting the borders and position of the middle mediastinum

### Contents of the Middle Mediastinum

The structures within this region can be systematically grouped into organs, blood vessels, nerves, and lymphatics. 

#### 1. Viscera (Organs and Tubes)
*   **[[Heart]]**: Enclosed within the fibroserous pericardial sac and [[pericardial cavity]].
*   **Pericardium**: The protective covering of the heart.
*   **Tracheal bifurcation**: The lowest portion of the [[trachea]] dividing into the right and left main bronchi.

#### 2. Arteries
*   **[[Ascending aorta]]**: The initial segment of the aorta originating from the [[left ventricle]].
*   **[[Pulmonary trunk]]**: Originating from the [[right ventricle]] and dividing into the right and left [[pulmonary arteries]].

#### 3. Veins
*   **Lower half of the [[Superior vena cava]] (SVC)**: Formed by the union of the brachiocephalic veins, it enters the [[right atrium]] here.
*   **Terminal part of the [[Azygos vein]]**: Arches forward to join the posterior aspect of the superior vena cava.
*   **[[Pulmonary veins]]**: The right and left (superior and inferior) pulmonary veins carrying oxygenated blood to the [[left atrium]].

#### 4. Nerves
*   **Phrenic nerves** (Right and Left): Descend vertically along the lateral aspects of the pericardium to supply the diaphragm.
*   **[[Deep cardiac plexus]]**: Autonomic nerve plexus situated near the bifurcation of the trachea, providing innervation to the heart.

#### 5. Lymphatics
*   **[[Tracheobronchial lymph nodes]]**: Specifically the hilar, subcarinal, and lower paratracheal lymph node groups located around the bifurcation of the trachea and main bronchi.

---

### Mnemonic to Remember Contents
To easily recall the major contents of the Middle Mediastinum, remember **HAPPTy Veins**:
*   **H**eart & Pericardium
*   **A**scending Aorta & Azygos (terminal part)
*   **P**hrenic nerves & Plexus (deep cardiac)
*   **P**ulmonary trunk & arteries
*   **T**racheal bifurcation (and Tracheobronchial nodes)
*   **V**eins (Pulmonary veins & lower Superior Vena Cava)

---

### Clinical Anatomy & Pathology

*   **Mediastinal Syndrome**: Space-occupying lesions in the middle mediastinum (e.g., bronchogenic carcinoma, Hodgkin's lymphoma causing massive lymph node enlargement, or an aortic aneurysm) can compress adjacent vital structures.
    *   *Compression of SVC*: Leads to severe venous engorgement in the head, neck, and upper limbs (SVC Syndrome).
    *   *Compression of Trachea/Bronchi*: Manifests as severe dyspnea and chronic cough.
    *   *Compression of Phrenic nerve*: Can cause ipsilateral paralysis or paradoxical movement of the [[diaphragm]].
*   **Cardiac Tamponade**: A rapid accumulation of fluid or blood in the pericardial sac (located squarely in the middle mediastinum) resulting in the restriction of cardiac ventricular filling and drastically decreased cardiac output.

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
