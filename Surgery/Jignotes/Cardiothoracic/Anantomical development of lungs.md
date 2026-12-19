---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 231
---

# Anantomical development of lungs

Based on the provided sources, the detailed histological stages of embryological lung development (e.g., pseudoglandular, canalicular, saccular, alveolar stages) are not explicitly detailed. However, the sources provide extensive information regarding **developmental anomalies**, structural malformations, and the clinical anatomy resulting from errors during lung and foregut development. The following notes focus on the **Clinical Anatomy of Lung Development and Associated Congenital Anomalies**.

### 1. Development of the Trachea and Oesophagus (Foregut Separation)
The [[Examination of the Newborn#Respiratory System|respiratory system]] and the upper [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] share a common embryological origin from the primitive **foregut**. A key developmental milestone is the separation of the trachea (anteriorly) from the oesophagus (posteriorly). Errors during this separation process lead to fistulas and atresias.

#### Tracheo-Oesophageal Fistula (TEF) and Oesophageal Atresia (EA)
Failure of the foregut to separate completely or recanalize results in Tracheo-oesophageal Fistula.
*   **Classification:** The gross anatomical variations are often classified using the **Vogt** or **Gross** classification systems.
*   **Commonest Variant (Type C):**
    *   Consists of a proximal **oesophageal atresia** (blind upper pouch) and a distal **tracheo-oesophageal fistula** (connection between the distal oesophagus and the trachea).
    *   This accounts for **85%** of cases.
*   **Other Variants:**
    *   **Type A:** Pure atresia without fistula (both ends blind).
    *   **Type B:** Proximal fistula with distal atresia.
    *   **Type D:** Double fistula (both proximal and distal ends connect to trachea).
    *   **Type E (or H-type):** Fistula without atresia (patent oesophagus with a connection to the trachea). This presents later with choking and recurrent aspiration.

> [!warning] Diagram Alert
> Classification of Tracheo-oesophageal Fistula showing Types A, B, C, D and H-type

*   **Clinical Presentation:**
    *   Polyhydramnios (antenatal).
    *   Respiratory distress and choking on feeding.
    *   Excessive drooling of saliva.
    *   Inability to pass a nasogastric tube (coiling of the tube).

### 2. Development of the Diaphragm and Lung Space
Lung development is dependent on adequate space within the thoracic cavity. The diaphragm develops to separate the thoracic and abdominal cavities.

#### Congenital Diaphragmatic Hernia (CDH)
*   **Mechanism:** Failure of the pleuroperitoneal membrane to close leads to a defect in the diaphragm, allowing abdominal viscera (bowel, stomach, liver) to herniate into the chest.
*   **Location:**
    *   **Bochdalek Hernia:** Occurs posterolaterally. It is much more common on the **Left side** (> Right side) because the liver protects the right side.
    *   **Morgagni Hernia:** rare anterior defect.
*   **Developmental Consequences:**
    *   **Pulmonary Hypoplasia:** The physical presence of bowel in the chest compresses the developing lung, preventing normal growth.
    *   **[[Pulmonary Hypertension]]:** The pulmonary vasculature fails to develop normally, leading to high resistance.
    *   **Scaphoid Abdomen:** The abdomen appears sunken because the viscera are displaced into the chest.

### 3. Developmental Lung Malformations
Errors in the development of the lung buds and mesodermal elements can lead to specific masses or structural defects.

*   **[[Pulmonary Sequestration]]:**
    *   A segment of lung tissue that develops independently and has **no connection** to the tracheobronchial tree.
    *   It typically receives its blood supply from an anomalous systemic artery (e.g., from the aorta) rather than the pulmonary circulation.
*   **Pulmonary Hamartoma:**
    *   The most common benign tumour of the lung.
    *   It is a developmental abnormality containing disordered arrangement of normal tissue elements: **mesothelial** and **endothelial** elements (cartilage, fat, smooth muscle).
    *   **Coin Lesion:** Often presents as a solitary "coin-shaped" lesion on chest X-ray.
*   **Bronchogenic Cysts:**
    *   These are cystic lesions found in the mediastinum (usually middle mediastinum) resulting from abnormal budding of the foregut.
*   **Congenital Cystic Adenomatoid Malformation (CCAM):**
    *   Now often referred to as Congenital Pulmonary Airway Malformation (CPAM). It involves cystic dilation of terminal bronchioles.

### 4. Associated Developmental Syndromes
Lung and foregut anomalies rarely occur in isolation. They are frequently part of a spectrum of mesodermal defects.

#### VACTERL Association
A non-random association of birth defects. If a patient has a Tracheo-oesophageal Fistula or Esophageal Atresia, one must screen for the following:

*   **V** - Vertebral defects
*   **A** - [[Anorectal malformation in neonate|Anorectal malformations]]
*   **C** - Cardiac defects
*   **T** - Tracheo-oesophageal fistula
*   **E** - Esophageal atresia
*   **R** - Renal anomalies
*   **L** - Limb defects

***Mnemonic: VACTERL***

### 5. Other Related Developmental Anomalies
*   **Pectus Excavatum (Funnel Chest):** A congenital deformity where there is posterior concavity of the sternum. It can reduce pulmonary ventilatory capacity.
*   **Pectus Carinatum (Pigeon Chest):** The sternum bows forward. It can be congenital or a sequel to childhood respiratory disease.
*   **Azygos Lobe:** An anatomical variant created when the azygos vein arches over the apex of the right lung during development, creating a deep fissure.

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
