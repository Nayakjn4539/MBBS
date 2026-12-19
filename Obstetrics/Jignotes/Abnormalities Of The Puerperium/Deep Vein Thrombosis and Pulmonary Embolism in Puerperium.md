---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of The Puerperium
up: 214
---

# Deep Vein Thrombosis and Pulmonary Embolism in Puerperium

### Pathophysiology of Thromboembolism in the Puerperium

Pregnancy and the puerperium represent a physiological hypercoagulable state. The risk of developing [[venous thromboembolism]] is increased by up to 6 times during this period because all three components of Virchow's triad are exacerbated:
1.  **Stasis of blood:** Decreased venous return due to compression by the gravid uterus and prolonged bed rest.
2.  **Endothelial injury:** Trauma to pelvic veins during normal delivery or [[cesarean section]].
3.  **Hypercoagulability:** Increased levels of clotting factors and reduced fibrinolytic activity.

---

### Deep Vein Thrombosis (DVT)

[[Deep Vein Thrombosis]] refers to the formation of a blood clot within the deep veins, most commonly occurring in the lower extremities or pelvic veins. Interestingly, left-sided DVT is notably more common than right-sided DVT during the perinatal period.

#### Clinical Features
*   Pain, tenderness, and swelling of the affected lower limb.
*   Erythema and warmth over the affected area.
*   **Homan's sign:** Sharp pain in the calf muscles upon passive dorsiflexion of the foot is a classic (though non-specific) clinical sign.
*   Unexplained low-grade fever. 

#### Diagnostic Investigations
*   **Venous Doppler / Compression ultrasonography:** The initial imaging modality of choice for suspected DVT.
*   **MR venography:** Highly useful in the puerperium for accurately assessing the pelvic veins.
*   **D-dimer assay:** Not highly sensitive or specific during pregnancy and the puerperium because D-dimer levels are naturally elevated in normal pregnancy, preeclampsia, and multifetal gestations. However, significantly high levels (>500 ng/mL) can point toward active thrombosis.

---

### Pulmonary Embolism (PE)

Pulmonary Embolism is a life-threatening complication where a thrombus (often dislodged from a DVT) travels to and occludes the pulmonary arterial circulation.

#### Clinical Features
*Mnemonic to remember the presentation of PE:* **"PE CHEST"**
*   **P** - Pleuritic chest pain
*   **E** - ECG changes (e.g., tachycardia)
*   **C** - Cyanosis / Cough
*   **H** - Hemoptysis
*   **E** - Elevated respiratory rate (Tachypnea)
*   **S** - Sudden onset of symptoms
*   **T** - Tachycardia

#### Diagnostic Investigations
The diagnostic workup requires prompt action due to the high mortality risk.
*   **Baseline tests:** Chest X-ray, Electrocardiography (ECG), and Arterial blood gas analysis (often showing hypoxemia).
*   **Echocardiography:** To detect right ventricular strain or pulmonary hypertension.
*   **Definitive Imaging:**
    *   **Computed tomographic pulmonary angiography (CTPA):** The preferred advanced imaging test.
    *   **Ventilation-perfusion scintigraphy (V/Q scan):** Used as a reliable alternative if CTPA is unavailable or inconclusive.
    *   **Magnetic resonance pulmonary angiography** and **Intravascular pulmonary angiography**.

> [!warning] Diagram Alert
> algorithmic flowchart for the diagnosis of suspected pulmonary embolism using compression ultrasonography followed by ctpa or ventilation perfusion scan

---

### Management of DVT and PE

Management aims to halt thrombus propagation, prevent the embolization of existing clots, and restore venous patency. 

#### 1. General Measures
*   **Bed Rest & Elevation:** Immediate strict bed rest with elevation of the affected limb until acute pain subsides.
*   **Mobilization:** Gentle movement in bed is allowed by the end of the first week once acute symptoms settle.
*   **Elastic compression stockings:** High-quality graduated compression stockings should be fitted before mobilizing and must be continued for 1 to 2 years to prevent postthrombotic complications like chronic venous ulcers and persistent leg edema.

#### 2. Anticoagulation Therapy

The cornerstone of medical management is therapeutic anticoagulation.

| Medication | Route & Dosage Guidelines | Monitoring & Safety Notes |
| :--- | :--- | :--- |
| **Unfractionated Heparin (UFH)** | Initial IV loading dose followed by maintenance infusion. Continued for at least 7–10 days. | Prolongation of activated partial thromboplastin time (APTT) to 1.5–2.5 times the control indicates safe and effective therapy. Serum heparin level should be 0.1–0.2 U/mL. |
| **Low Molecular Weight Heparin (LMWH)** | e.g., Enoxaparin 40 mg daily. | Highly safe. It does not cross the placenta (if used antepartum) and has a more predictable pharmacokinetic profile than UFH. |
| **Fondaparinux** | Synthetic pentasaccharide inhibiting [[Coagulation Cascade)\|Factor Xa]]. | Excellent alternative for patients with heparin-induced thrombocytopenia or heparin allergy. |
| **Warfarin** (Coumarin series) | Oral administration. Initial single dose of 7 mg for 2 days. Maintenance dose depends on INR (usually 5–9 mg daily). | Needs an overlap with heparin for at least 3 days. Target International Normalized Ratio (INR) is 2.0–3.0. Therapy continues for 3–6 months. *Safe for breastfeeding mothers*. |

#### 3. Advanced Interventions and Surgery
In severe, recalcitrant, or massive cases where standard medical therapy fails or is contraindicated, advanced modalities are utilized:
*   **Vena Cava Fillers (Filters):** Deployed in the inferior vena cava to prevent clot migration to the lungs in patients with recurrent pulmonary embolism or those with absolute contraindications to anticoagulant therapy. The vena cava may alternatively be ligated completely using teflon clips.
*   **Fibrinolytic agents:** Drugs such as streptokinase are administered to produce rapid resolution of massive, life-threatening pulmonary emboli.
*   **Venous thrombectomy:** A major surgical intervention reserved for massive iliofemoral vein thrombosis or massive pulmonary embolus causing severe hemodynamic instability.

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
