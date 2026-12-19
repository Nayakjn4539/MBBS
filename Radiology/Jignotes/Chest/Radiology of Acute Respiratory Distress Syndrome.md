---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 90
---

# Radiology of Acute Respiratory Distress Syndrome

# Radiology of Acute Respiratory Distress Syndrome (ARDS)

## 1. Pathophysiology and Clinical Context
Acute Respiratory Distress Syndrome (ARDS) represents a severe, life-threatening form of noncardiogenic pulmonary edema. It is characterized by increased permeability of the pulmonary vasculature, which allows protein-rich fluid to leak into the interstitial and alveolar spaces despite normal hydrostatic pressures (indicated by a normal pulmonary capillary wedge pressure). Pathologically, this profound inflammatory response manifests as Diffuse Alveolar Damage (DAD). Clinically, patients present with severe hypoxemia typically 12 to 24 hours after a major precipitating event, rapidly progressing to respiratory failure without prior lung disease. 

## 2. Etiology of ARDS
ARDS can be triggered by either direct insults to the lung parenchyma or indirect systemic inflammatory responses. 

*Mnemonic to remember common exam-tested causes:* **B-A-S-I-C P-A-N-T-S**
*   **B**urns (Extensive and severe)
*   **A**spiration (Chemical pneumonitis from acidic gastric contents, known as Mendelson's syndrome)
*   **S**epticemia / Systemic Inflammatory Response Syndrome (SIRS)
*   **I**nfection (Severe primary bacterial or viral pneumonia)
*   **C**oagulopathy (Disseminated Intravascular Coagulation)
*   **P**ancreatitis (Severe acute episodes causing systemic enzyme release)
*   **A**ccidents / Trauma (Major skeletal trauma, pulmonary contusions, fat embolism)
*   **N**ear-drowning (Note: there is no significant radiological difference between freshwater and seawater drowning)
*   **T**ransfusion-Related Acute Lung Injury (TRALI, a leading cause of transfusion-related mortality)
*   **S**hock (Hypovolemic or profound circulatory collapse)

## 3. Radiological Staging and Evolution
The radiological progression of ARDS closely mirrors its underlying pathological evolution, typically divided into three distinct phases.

### Stage I: The Acute Phase (0 to 24 hours)
*   **Pathophysiology:** Widespread shedding of the alveolar epithelium and endothelial capillary lining occurs. 
*   **Radiological Signs:** Because there is very little increase in extravascular fluid initially, the chest radiograph (CXR) is often **deceptively normal** in the first 24 hours.

### Stage II: The Exudative Phase (24 to 36 hours)
*   **Pathophysiology:** Massive leakage of protein-rich fluid into the lungs occurs, accompanied by the formation of hyaline membranes.
*   **Radiological Signs:**
    *   The earliest findings are patchy, ill-defined airspace opacities in both lungs.
    *   This rapidly progresses to widespread, nearly symmetrical airspace consolidation (diffuse "white-out").
    *   **Air bronchograms** are a prominent feature due to the fluid-filled alveoli outlining patent, air-filled bronchi.
    *   *Crucial negative finding:* Pleural effusions are typically **absent** or extremely small.

### Stage III: The Proliferative and Fibrotic Phase (3 to 14+ days)
*   **Pathophysiology:** Slow resolution begins, marked by interstitial fibrosis and the proliferation of Type II pneumocytes.
*   **Radiological Signs:**
    *   The dense consolidation gradually clears, but often transitions into a coarse reticular or interstitial pattern.
    *   Due to permanent scarring and fibrosis, the chest radiograph may never return completely to normal.

## 4. Computed Tomography (CT) Features
While portable CXR is the standard daily tool in the ICU, High-Resolution CT (HRCT) provides profound insights into the pathophysiology of ARDS and is highly sensitive for detecting hidden complications.
*   **Gravitational Gradient (Anterior-Posterior):** CT reveals widespread consolidation and ground-glass opacities (GGO) that characteristically increase in density towards the dependent (posterior) regions of the lungs. This represents gravity-dependent atelectasis and edema.
*   **Spared Lobules:** The disease distribution is often inhomogeneous, with occasional spared secondary pulmonary lobules interspersed among severely consolidated areas.
*   **Postural Redistribution:** Turning the patient to a prone position can physically redistribute this density gradient, clearing the posterior opacities and shifting them anteriorly, which helps recruit non-aerated lung tissue.

## 5. Differentiating ARDS vs. Cardiogenic Pulmonary Edema
Distinguishing ARDS from left ventricular failure is one of the most frequently tested concepts and a critical daily challenge in the ICU.

| Feature | ARDS (Non-cardiogenic Edema) | Cardiogenic Pulmonary Edema |
| :--- | :--- | :--- |
| **Heart Size** | Normal | Enlarged (Cardiomegaly) |
| **Distribution of Edema** | Peripheral and nearly symmetrical | Central, perihilar ("Bat wing" appearance) |
| **Pulmonary Capillary Wedge Pressure** | Normal (< 18 mmHg) | Elevated (> 18 mmHg) |
| **Vascular Pedicle & Upper Lobe Veins** | Normal pedicle width; no cephalization | Widened pedicle; upper lobe venous diversion (cephalization) |
| **Pleural Effusions** | Rare / Absent | Very Common |
| **Septal Lines (Kerley B)** | Usually absent | Typically present |
| **Air Bronchograms** | Very common | Less common |

## 6. Complications of ARDS
Patients with ARDS frequently require aggressive, prolonged positive-pressure mechanical ventilation, which introduces its own set of severe iatrogenic complications. 
*   **Ventilator-Induced Barotrauma:** High inflationary pressures and large tidal volumes in non-compliant lungs lead to alveolar rupture.
    *   *Pulmonary Interstitial Emphysema (PIE):* Gas tracks backward through the peribronchovascular sheath. This is a crucial early warning sign and the precursor to macroscopic leaks.
    *   *Pneumomediastinum & Pneumothorax:* Air dissects into the mediastinum or pleural space. Pneumothoraces in ARDS are life-threatening emergencies that require immediate drainage.
    *   *Subcutaneous Emphysema:* Air escapes into the soft tissues of the chest wall and neck.
*   **Superadded Infections:** Secondary bacterial pneumonias are common but notoriously difficult to diagnose on a plain radiograph because the lungs are already diffusely opaque. CT is highly valuable in these scenarios to identify hidden complications, such as a loculated lung abscess.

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
