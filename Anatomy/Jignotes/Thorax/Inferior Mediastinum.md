---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 455
---
# Inferior Mediastinum

The inferior mediastinum is the lower subdivision of the thoracic cavity's median septum, located below an imaginary transverse plane that passes from the sternal angle anteriorly to the lower border of the T4 vertebra posteriorly. It is bounded inferiorly by the respiratory diaphragm. For descriptive and anatomical purposes, the [[pericardium]] and its contents further divide the inferior mediastinum into three distinct compartments: the [[anterior mediastinum]], the [[middle mediastinum]], and the [[posterior mediastinum]].

> [!warning] Diagram Alert
> sagittal section of the thorax showing the subdivisions of the mediastinum into superior, anterior, middle, and posterior parts

#### 1. Anterior Mediastinum
This is a narrow, triangular space situated between the sternal body and the [[fibrous pericardium]]. It is wider inferiorly and may be completely absent superiorly (above the fourth costal cartilage) if the left and right parietal pleura meet in the midline. 

*   **Boundaries**:
    *   *Anterior*: Body of the [[sternum]], the fifth to seventh costal cartilages, and the transversus thoracis muscle.
    *   *Posterior*: Fibrous pericardium.
    *   *Lateral*: Right and left mediastinal pleura.
*   **Contents**:
    *   Thymic remnants (often replaced by fatty tissue in adults).
    *   Loose areolar tissue.
    *   Parasternal lymph nodes and lymphatic vessels draining from the [[liver]].
    *   Mediastinal branches of the [[internal thoracic artery]].

#### 2. Middle Mediastinum
The middle mediastinum is the broadest part of the entire [[mediastinum]] and predominantly houses the central cardiovascular structures. 

*   **Contents**:
    *   The [[heart]] enclosed within the [[pericardial cavity]] and fibrous pericardium.
    *   **Arteries**: [[Ascending aorta]] and the [[pulmonary trunk]] dividing into the left and right [[pulmonary arteries]].
    *   **Veins**: Inferior portion of the [[superior vena cava]] (with the [[azygos vein]] joining it) and the right and left [[pulmonary veins]] (superior and inferior).
    *   **Nerves**: Right and left phrenic nerves and the [[deep cardiac plexus]].
    *   **Respiratory structures**: Tracheal bifurcation and the right and left main bronchi.
    *   **Lymphatics**: Hilar, subcarinal, and lower paratracheal ([[tracheobronchial lymph nodes]]).

#### 3. Posterior Mediastinum
The posterior mediastinum is a relatively long and narrow vertical space situated behind the pericardium and extending down to the respiratory diaphragm. 

*   **Boundaries**:
    *   *Anterior*: Fibrous pericardium, pulmonary vessels, tracheal bifurcation, and the posterior surface of the respiratory diaphragm.
    *   *Posterior*: Lower eight [[thoracic vertebrae]] (T5 to T12), the intervening intervertebral discs, and the anterior longitudinal ligament.
    *   *Lateral*: Mediastinal pleura.
*   **Contents**:
    *   **Tubes**: Esophagus and the [[thoracic duct]].
    *   **Arteries**: Descending thoracic aorta and its branches.
    *   **Veins**: The azygos venous system, comprising the azygos vein, [[hemiazygos vein]], and [[accessory hemiazygos vein]].
    *   **Nerves**: Right and left vagus nerves (forming the anterior and posterior vagal trunks), right and left sympathetic trunks, and the splanchnic nerves (greater, lesser, and least).
    *   **Lymphatics**: Posterior mediastinal [[lymph nodes]] (e.g., paraesophageal and retrotracheal nodes).

**Mnemonic for Contents of Posterior Mediastinum:**
**DATES-VP**
*   **D**escending thoracic aorta
*   **A**zygos vein
*   **T**horacic duct
*   **E**sophagus
*   **S**ympathetic chain
*   **V**agus nerve
*   **P**osterior intercostal vessels

> [!warning] Diagram Alert
> transverse section of the thorax at the level of the T8 vertebra highlighting the spatial relationships of the contents of the posterior mediastinum

#### 4. Clinical Anatomy
*   **Mediastinal Syndrome**: Because there is very little loose connective tissue between the mobile organs of the mediastinum, inflammatory fluids or rapidly expanding neoplasms can readily compress these structures. Compression by masses such as bronchogenic carcinoma, Hodgkin's disease (causing enlarged lymph nodes), or an aortic aneurysm results in a collection of signs known as mediastinal syndrome. 
    *   *Superior vena cava compression*: Results in profound engorgement of veins in the upper half of the body.
    *   *[[Trachea]] compression*: Causes progressive dyspnea and severe cough.
    *   *Esophagus compression*: Presents as dysphagia (difficulty swallowing).
    *   *Left recurrent laryngeal nerve compression*: Leads to vocal cord paralysis and hoarseness of voice (dysphonia).
    *   *[[Phrenic nerve]] compression*: Causes unilateral paralysis of the respiratory diaphragm.
    *   *Intercostal nerve compression*: Generates severe pain radiating along the supplied [[dermatomes]], medically termed intercostal neuralgia.

---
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
