---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 243
---
# Pulmonary Sequestration

### Definition
Pulmonary Sequestration is a congenital malformation characterized by a mass of non-functioning lung tissue that lacks normal communication with the [[tracheobronchial tree]] and receives its blood supply from an anomalous systemic artery rather than the pulmonary circulation.

### Classification
Sequestrations are classified into two distinct types based on their relationship with the visceral pleura of the surrounding lung.

| Feature | Intralobar Sequestration (ILS) | Extralobar Sequestration (ELS) |
| :--- | :--- | :--- |
| **Pleural Covering** | Shares the same visceral pleura as the adjacent normal lung lobe. | Has its own separate visceral pleura (completely separate from the lung). |
| **Blood Supply** | **Arterial:** Systemic (Thoracic/Abdominal Aorta).<br>**Venous:** Pulmonary veins (to Left Atrium). | **Arterial:** Systemic (Thoracic/Abdominal Aorta).<br>**Venous:** Systemic (Azygos, Hemiazygos, or IVC). |
| **Location** | Usually Lower Lobes (Posterior basal segments). <br>Left > Right (60:40). | Left side (90%); often between lower lobe and diaphragm. |
| **Presentation** | Late childhood or Adulthood. | Neonates or Infancy (often incidental). |
| **Associations** | Rarely associated with other anomalies. | Frequently associated with other congenital anomalies (e.g., Congenital Diaphragmatic Hernia, Cardiac defects, Pulmonary Hypoplasia). |
| **Frequency** | Common (75% of cases). | Less Common (25% of cases). |

### Pathophysiology
*   **Embryology:** Believed to arise from an accessory lung bud that develops from the foregut.
*   **ILS:** May result from the sequestration of a lung bud that is later overgrown by the developing normal lung. Some theories suggest it might be an acquired lesion due to chronic bronchial obstruction and pneumonia, leading to parasitization of systemic blood supply.
*   **ELS:** Arises from an accessory lung bud that maintains its separate identity.

### Clinical Features
The clinical presentation depends largely on the type (ILS vs. ELS).

*   **Asymptomatic:** Many cases, particularly ELS, are incidental findings on imaging for other reasons.
*   **Recurrent Pulmonary Infections:** The hallmark of ILS. Patients present with recurrent [[pneumonia]], lung abscesses, or bronchitis in the same anatomical location.
*   **Respiratory Distress:** Seen in neonates with large ELS causing compression.
*   **Hemoptysis:** Can occur if there is a fistulous communication with the normal airway.
*   **High-output Cardiac Failure:** Rare, caused by a large left-to-right shunt (more common in large ILS).

### Investigations
The primary goal is to confirm the diagnosis and, crucially, to identify the **aberrant systemic arterial supply** prior to surgery to prevent accidental hemorrhage.

*   **Chest X-Ray (CXR):**
    *   May show a persistent opacity, cystic lesion, or consolidation, typically in the lower lobes (retrocardiac area on the left).
    *   Air-fluid levels may be seen if the sequestration is infected or communicates with the airway.
*   **CT Angiography (CTA) of the Chest:**
    *   **Investigation of Choice.**
    *   Demonstrates the lung mass and clearly delineates the **aberrant systemic feeding artery** arising from the aorta.
    *   Differentiates between sequestration and other lung lesions (e.g., [[Lung Abscess]], [[Bronchogenic Cyst]], [[Cancer Epidemiology|Lung Cancer]]).
*   **MRI/MRA:** Excellent for visualizing vascular anatomy without radiation; useful in pediatric patients.
*   **Arteriography:** Historically the gold standard but largely replaced by CTA/MRA.

> [!warning] Diagram Alert
> Drawing of the thoracic cage showing the lungs. On the left lower lobe, depict a sequestered mass. Draw a distinct artery coming directly off the descending aorta feeding this mass, illustrating the anomalous systemic supply.

### Differential Diagnosis
*   Pneumonia (Recurrent)
*   Lung Abscess
*   [[Bronchiectasis]]
*   Congenital Cystic Adenomatoid Malformation (CCAM/CPAM)
*   Bronchogenic Cyst
*   Mediastinal Tumor (Neurogenic tumor)
*   [[Diaphragmatic Hernia]]

### Treatment
The definitive management is usually surgical, especially for symptomatic cases.

**1. Surgical Resection**
*   **Intralobar Sequestration:** Usually requires a **Lobectomy** of the affected lobe because the sequestration is intimately connected to the normal lung parenchyma within the same pleura.
*   **Extralobar Sequestration:** Simple **Excision (Sequestrectomy)** is sufficient because it has its own pleural envelope and can be separated from the normal lung.
*   **Approach:**
    *   **VATS (Video-Assisted Thoracoscopic Surgery):** The preferred approach for most elective cases.
    *   **Thoracotomy:** Used for complex cases, dense adhesions from recurrent infections, or massive hemoptysis.

**Critical Surgical Safety Point:**
*   The surgeon must carefully identify, ligate, and divide the **aberrant systemic artery** *before* dealing with the lung tissue. Accidental transection of this high-pressure artery can lead to fatal hemorrhage and retraction of the vessel into the mediastinum or abdomen.

**2. Endovascular Embolization**
*   Can be used to occlude the feeding artery.
*   Primary treatment in high-risk surgical candidates.
*   Pre-operative adjunct to reduce vascularity and risk of bleeding.
*   In neonates with large shunting, it can treat cardiac failure.

---
### Mnemonic for Extralobar Sequestration: The "E"s
*   **E**xternal to normal pleura.
*   **E**arly diagnosis (Neonates/Infants).
*   **E**xtra anomalies (Diaphragmatic hernia, heart defects).
*   **E**asy to resect (Simple excision, no lobectomy needed).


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
