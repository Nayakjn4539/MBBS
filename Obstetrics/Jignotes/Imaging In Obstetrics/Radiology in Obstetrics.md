---
status: pending
tags: []
subject: Obstetrics
topic: Imaging In Obstetrics
up: 301
---

# Radiology in Obstetrics

### Principles of Diagnostic Imaging in Obstetrics
Imaging in obstetrics is indicated for the purpose of diagnosis and therapy for either the fetus or the mother. While most imaging studies are harmless or associated with minimal fetal risks, radiography utilizing [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]] is of the most concern. 

The fundamental principles for the use of diagnostic imaging during pregnancy include:
*   **Risk-Benefit Ratio:** The clinical benefits of the radiation exposure must outweigh the potential risks of the procedure to the fetus.
*   **Minimum Dose:** The minimum radiation dose (typically <5 rads) should be utilized. According to the American College of Radiology, no single diagnostic procedure results in a radiation dose significant enough to threaten embryo-fetal well-being.
*   **Shielding:** Appropriate fetal shielding should be employed whenever possible.
*   **Timing:** The first trimester should preferably be avoided due to the higher sensitivity of the embryo to teratogenic effects. 
*   **Alternative Modalities:** The safety and efficacy of [[ultrasonography]] (USG) or [[magnetic resonance imaging]] (MRI) must always be considered as primary alternatives.

### Fetal Radiation Exposure and Dosimetry
To accurately estimate fetal risk, the approximate X-ray dosimetry for various procedures must be known. High radiation doses can lead to growth restriction, malformations, impaired brain function, and cancer. However, standard diagnostic radiological procedures deliver very low doses. 

*   **Chest Radiograph (AP view):** The most commonly used study in pregnancy. Fetal exposure is exceptionally small at **0.0007 Gy (0.07 mrad)**.
*   **Abdominal Radiograph:** Because the fetus is directly in the X-ray beam, the dose is higher, typically around **0.001 Gy (100 mrad)**.
*   **Intravenous Pyelogram:** May exceed **0.005 Gy (500 mrad)** due to the need for multiple films. 
*   **Trauma Series:** Radiographs of the extremities, skull, or ribs deliver very low doses to the fetus due to the distance from the target area.
*   **Computed Tomography (CT):** 
    *   *CT Pelvimetry:* Used prior to attempting a vaginal breech delivery. Fetal dose approaches **0.015 Gy (1.5 rad)**, but low-exposure techniques can reduce this to **0.0025 Gy (0.25 rad)**.
    *   *Multidetector CT (MDCT):* Used for evaluating pulmonary embolism, appendicitis, or urolithiasis. Dosimetry varies based on the pitch and protocol used.

### Use of Radiocontrast Agents and Nuclear Medicine
*   **Radiopaque Contrast Agents:** Iodinated contrast agents are unlikely to cause fetal harm and may provide diagnostic benefit. They should be used during pregnancy only if the potential benefit unequivocally justifies the potential risk to the fetus.
*   **Nuclear Medicine Studies:** These involve tagging a radioactive element (like technetium-99m) to a carrier. Fetal radiation exposure depends on placental transfer and renal clearance (due to fetal proximity to the maternal bladder).
*   **Radioactive Iodine:** The use of radioactive isotopes of iodine is strictly contraindicated for therapeutic and diagnostic use during pregnancy because it concentrates and persists in the fetal thyroid, risking destruction of the fetal gland.

> [!warning] Diagram Alert
> flowchart illustrating the decision-making process for choosing imaging modalities in pregnant women based on risk-benefit analysis, gestational age, and specific maternal/fetal indications

### Historical/Specific Obstetrical Uses of X-Ray
While largely replaced by real-time ultrasonography, a straight X-ray of the abdomen was historically utilized to gather specific fetal information.

#### Assessment of Fetal Maturity
Radiographic thickness and density of the fetal skull bone shadow and the appearance of specific ossification centers were used to gauge gestational age:
*   **Lower end of the femur:** Appears at 36–37 weeks of gestation.
*   **Upper end of the tibia:** Appears at 38–40 weeks of gestation.

#### Diagnosis of Intrauterine Fetal Death (IUFD)
Straight X-ray of the abdomen is rarely done at present for IUFD, but classic radiographic signs include:
*   **Spalding sign:** The irregular overlapping of the cranial bones on one another. This occurs due to the liquefaction of the brain matter and the softening of the ligamentous structures supporting the cranial vault. It usually appears 7 days after fetal death.
*   **Hyperflexion of the spine:** Frequently seen due to loss of fetal muscle tone.
*   **Crowding of the ribs:** Appears with a loss of normal parallelism of the rib shadows.
*   **Robert's sign:** The appearance of a gas shadow in the chambers of the fetal heart and great vessels. This can appear as early as 12 hours after death and provides conclusive evidence of IUFD.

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
