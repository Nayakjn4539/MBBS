---
status: pending
tags: []
subject: Radiology
topic: Musculo-Skeletal System
up: 190
---

# Dual-Energy X-ray Absorptiometry

# Dual-Energy X-ray Absorptiometry (DXA / DEXA Scan)

**Dual-Energy X-ray Absorptiometry (DXA)** is the absolute gold standard imaging modality for the diagnosis of osteoporosis and the quantitative assessment of Bone Mineral Density (BMD). 

## Principles and Mechanism
*   **How it Works:** DXA utilizes a highly collimated X-ray beam operating at two distinct energy levels. This dual-energy approach allows the system to accurately subtract soft tissue attenuation from the image, completely isolating the bone mineral content for measurement.
*   **Evolution:** DXA has largely replaced Dual Photon Absorptiometry (DPA) by replacing the radioactive Gadolinium-153 isotope source with a much safer, more efficient X-ray tube.
*   **Advantages:**
    *   **Speed:** A typical scan is extremely fast, taking approximately 2 minutes to complete.
    *   **Safety:** Radiation doses to the patient are exceptionally low.
    *   **High Resolution:** Provides detailed geometric features of the bone alongside precise BMD measurements.

## Target Anatomical Sites
While BMD can theoretically be measured anywhere, DXA scans target specific high-yield, fracture-prone areas of the skeleton:
*   **Primary Axial Sites:** Lumbar spine and Proximal femur (hip). These sites are the most critical for predicting major osteoporotic fractures.
*   **Alternative/Peripheral Sites:** Whole body, forearm, and calcaneus (heel). These are used when primary sites are unsuitable.

## Understanding the Scores: T-Score vs. Z-Score
DXA scan results are reported using standard deviations (SD) from a reference mean. Understanding the difference between the two primary scores is highly tested and clinically crucial for correct diagnosis.

*Mnemonic to remember the scores:*
*   **T-Score** compares you to a **T**wenty-something (young, healthy peak bone mass).
*   **Z-Score** compares you to your **Z**ame (same) age and gender peers.

| Score Type | Reference Population | Clinical Significance |
| --- | --- | --- |
| **T-Score** | Compared to a standard **young adult population** of the same sex (representing peak bone mass). | Used by the World Health Organization (WHO) to officially define and diagnose osteopenia and osteoporosis in adults. |
| **Z-Score** | Compared to an **age and gender-matched** population. | Used primarily to identify secondary causes of osteoporosis. A severely low Z-score suggests that bone loss is worse than expected for the patient's age, warranting investigation into underlying metabolic or systemic diseases. |

## World Health Organization (WHO) Diagnostic Criteria
The official WHO classification for bone density relies strictly on the **T-score**.

| Diagnostic Category | T-Score Criteria | Explanation |
| --- | --- | --- |
| **Normal** | **T $\ge$ -1.0 SD** | Bone density is within 1 standard deviation of a healthy young adult. |
| **Osteopenia** | **-2.5 < T < -1.0 SD** | Low bone mass. Indicates a moderate risk for developing frank osteoporosis. |
| **Osteoporosis** | **T $\le$ -2.5 SD** | Significant loss of bone mineral density. High susceptibility to fragility fractures. |
| **Severe Osteoporosis** | **T $\le$ -2.5 SD + Fragility Fracture** | Established osteoporosis complicated by one or more low-trauma fractures. |

## Clinical Utility and Precision
*   **Fracture Prediction:** DXA measurements of the lumbar spine and hip are highly accurate predictors of future osteoporotic vertebral and proximal femur fractures.
*   **Treatment Monitoring:** Because it is highly sensitive to age-related changes, DXA is the primary tool used to monitor a patient's response to antiresorptive or anabolic bone therapies over time.
*   **Precision Errors:** The test is highly reproducible with very small precision errors:
    *   *Total body and forearm:* 1%
    *   *Lumbar spine:* 1-1.5%
    *   *Lateral spine:* 2-3%
    *   *Femoral neck:* 1.5-3%

## Diagnostic Pitfalls and False Positives
A major trap in interpreting DXA scans is the presence of overlying dense structures that can **falsely elevate** the Bone Mineral Density (BMD) reading, masking underlying osteoporosis. Always correlate with plain radiographs if the DXA numbers seem unexpectedly high or normal in a high-risk patient.

Common causes of falsely elevated DXA readings (especially at the lumbar spine) include:
1.  **Aortic Calcifications:** Severe atherosclerosis anterior to the spine adds extra mineral density to the path of the X-ray beam, artificially inflating the score.
2.  **Osteophytes:** Degenerative joint disease (osteoarthritis) produces dense bony spurs on the vertebrae that the machine registers as healthy bone mass.
3.  **Disc Space Narrowing:** Compresses the vertebral segments together, increasing the apparent density in the measured area.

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
