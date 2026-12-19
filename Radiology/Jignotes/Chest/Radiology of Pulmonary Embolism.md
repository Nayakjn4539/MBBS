---
status: pending
tags: []
subject: Radiology
topic: Chest
up: 94
---

# Radiology of Pulmonary Embolism

### Pathophysiology and Clinical Context
Pulmonary embolism (PE) occurs when a thrombus, most commonly originating from a deep vein thrombosis (DVT) in the lower limbs or pelvis, breaks free and occludes the pulmonary arterial circulation. This leads to an abrupt cessation of blood flow to the affected lung segments. 
*   **Clinical Presentation:** Patients typically present with acute breathlessness, chest pain, hypoxia, tachycardia, and hemoptysis, often in the setting of prolonged immobilization (e.g., post-surgery or leg fracture). 
*   **ECG Finding:** A classic *S1Q3T3* pattern indicates acute right ventricular overload.

### Diagnostic Approach & Algorithm
The workup for PE follows a structured, step-wise pathway:
1.  **D-Dimer:** An excellent initial screening test. It possesses a high negative predictive value, meaning a negative result reliably rules out a PE in low-to-intermediate risk patients.
2.  **Chest X-Ray (CXR):** The initial imaging investigation, though it is frequently normal in up to 30% of cases. Its main utility is to exclude other common causes of acute chest pain (e.g., pneumothorax, pneumonia).
3.  **CT Pulmonary Angiography (CTPA):** The *Investigation of Choice (IOC)*. It provides direct, non-invasive visualization of the thrombus. #pyqpg26 
4.  **Ventilation/Perfusion (V/Q) Scan:** The second-line investigation. It is particularly useful for patients who cannot tolerate intravenous iodinated contrast (e.g., renal failure, severe allergies) or when CTPA results are indeterminate.
5.  **Pulmonary Arteriography:** The historic *Gold Standard* for diagnosis. Because it is an invasive, catheter-based procedure, it is now largely replaced by CTPA and is typically reserved for cases where interventional embolectomy or thrombolysis is planned.

---

### Chest X-Ray (CXR) Findings
Although often normal or non-specific, a CXR in a PE patient can display highly specific, eponymous signs. 

*Mnemonic to remember CXR signs of PE:* **WHaMPF**
**W**estermark's sign | **Ha**mpton's hump | **M**elting ice cube sign | **P**alla's sign | **F**leischner's sign

| Sign | Pathophysiology & Description |
| :--- | :--- |
| **Westermark's sign** | Focal peripheral oligemia (hyperlucency) in the lung fields. Caused by an abrupt lack of blood flow distal to the occluding embolus. |
| **Hampton's hump** | A wedge-shaped or triangular opacity in the lung periphery with its base resting on the pleura and its convex apex pointing toward the hilum. This represents frank pulmonary infarction. |
| **Melting ice cube sign** | Refers to the rapid resolution pattern of a pulmonary infarct. Unlike pneumonia, which clears patchily, an infarct classically shrinks and clears from the periphery towards the center. |
| **Palla's sign** | Enlargement of the descending right pulmonary artery. It frequently shows an abrupt cut-off (also known as Chang's knuckle sign) due to the lodged thrombus. |
| **Fleischner's sign** | Enlargement of the main pulmonary artery due to acute pulmonary hypertension. *Fleischner's lines* (long curvilinear densities reaching the pleural surface) and an elevated hemidiaphragm may also be present. |

---

### CT Pulmonary Angiography (CTPA) Findings
CTPA is the most definitive, non-invasive imaging modality for identifying acute and chronic emboli.

**Direct Signs of Embolus**
*   **Polo mint sign:** Seen when the affected vessel is imaged in cross-section (axially). The thrombus appears as a central dark filling defect completely surrounded by a bright, hyperdense ring of contrast.
*   **Tram-track appearance:** Seen when the vessel is imaged longitudinally. The contrast flows in thin lines along the arterial walls, outlining the central non-enhancing thrombus.
*   **Complete cut-off sign:** An abrupt termination of the contrast-filled vessel caused by total luminal occlusion.

**Signs of Right Ventricular (RV) Strain**
Massive pulmonary emboli create significant back-pressure on the right side of the heart. CTPA can identify this life-threatening complication through:
*   **RV Dilatation:** The diameter of the right ventricle becomes visibly larger than the left ventricle, causing a reversal of the normal RV/LV ratio.
*   **Septal Bowing:** The interventricular septum shifts or bows toward the left ventricle.
*   **Contrast Reflux:** Backflow of intravenous contrast from the right atrium into the Inferior Vena Cava (IVC) and hepatic veins.

---

### Ventilation/Perfusion (V/Q) Scan
A V/Q scan utilizes radioactive aerosols (e.g., Xenon-133, Krypton-81m, or Technetium-99m aerosols) to evaluate alveolar Ventilation (V) and intravenously injected macroaggregated albumin (Tc99m-MAA) to evaluate capillary Perfusion (Q).

*   **The Classic PE Finding (Mismatched Defect):** A clot blocks arterial blood flow but does not block the bronchial airway. Thus, perfusion is absent (Q=0) while ventilation remains normal. This results in a V/Q ratio approaching infinity, classically termed a *Ventilation-Perfusion Mismatch*.
*   **Triple Match:** In cases where prolonged embolism leads to frank pulmonary infarction, fluid and edema fill the alveoli. This creates a perfusion defect, a ventilation defect, and a corresponding radiopaque lesion (like Hampton's hump) on the CXR.
*   **PIOPED Criteria:** V/Q scans are interpreted based on probability categories (High, Intermediate, Low, or Normal). A high probability scan (e.g., two or more large mismatched segmental defects) in a patient with strong clinical suspicion is sufficient to initiate treatment.

---

### Non-Thrombotic Emboli
Not all pulmonary emboli are caused by blood clots. The differential diagnosis for embolic occlusion includes:
*   **Fat Embolism:** Typically occurs 1 to 2 days post-trauma (e.g., long bone fractures). Features peripheral geographic ground-glass opacities, septal thickening, and small nodules with a normal heart size.
*   **Septic Embolism:** Strongly associated with IV drug abuse, tricuspid valve endocarditis, or infected indwelling catheters. Appears as multiple ill-defined nodules of varying sizes predominantly in the lower lobes, which frequently cavitate.
*   **Other Rare Emboli:** Amniotic fluid (causes cardiopulmonary arrest and acute pulmonary edema), tumor cells, talc (seen in IV drug abusers, leading to pulmonary hypertension), hydatid cysts, and iatrogenic materials (e.g., cement post-vertebroplasty or sheared catheter tips).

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
