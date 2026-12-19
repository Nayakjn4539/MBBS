---
status: pending
tags: []
  [Anatomy, RespiratorySystem, Lungs, ObliqueFissure, SurfaceMarking, Thorax]
subject: Anatomy
topic: Lungs
up: 496
---

# Oblique Fissure

### Oblique Fissure of the Lung

The oblique fissure is a major anatomical cleft present in both the [[Right lung]] and the [[Left lung]]. It cuts through the entire thickness of the lung parenchyma, except at the Hilum, dividing the lungs into distinct functional lobes.

#### Anatomical Function and Lobe Division

- **Left Lung:** The oblique fissure divides the lung into a superior lobe and an inferior lobe.
- **Right Lung:** The oblique fissure separates the inferior lobe from both the superior and middle lobes. It works in conjunction with the horizontal fissure, which separates the superior and middle lobes.
- **Spatial Orientation:** Because the fissure is set on an oblique plane, the inferior lobes are situated primarily posterior and inferior, whereas the superior (and middle on the right) lobes are situated primarily anterior and superior.

#### Course of the Fissure

Although highly similar in their overall trajectory, the left and right oblique fissures have subtle differences:

- **Left Oblique Fissure:** Begins on the mediastinal surface at the posterosuperior aspect of the hilum (near the pulmonary artery). It ascends obliquely and posteriorly to cross the posterior border of the lung roughly 6 cm below the apex. It then descends anteriorly across the Costal surface to reach the inferior border almost at its anterior limit. Finally, it ascends posteriorly on the mediastinal surface back to the inferior part of the hilum.
- **Right Oblique Fissure:** Follows an almost identical path to the left but is slightly less vertical in its descent.

#### Surface Markings and Projections

Clinically, mapping the oblique fissure on the thoracic wall is crucial for physical examination and surgical planning:

- **Posterior Origin:**
  - _Left Side:_ Arises at the posterior part (neck) of the 4th rib, level with the spinous process of the **T3** vertebra. (Alternatively, marked ~2 cm lateral to the T3 spine).
  - _Right Side:_ Arises at the posterior part of the 5th rib, level with the spinous process of the **T4** vertebra.
- **Lateral Course:** Crosses the 5th rib in the midaxillary line.
- **Anterior Termination:** Ends at the 6th costal cartilage or 6th rib, approximately 7.5 cm from the median plane (near the mid-clavicular line).

> **Mnemonic for the Surface Marking of the Oblique Fissure:**
> _“Abduct to Deduct”_
> If you ask a patient to fully abduct their upper limb (hand behind head), the medial border of their scapula perfectly traces the line of the oblique fissure! Deduct its location without memorizing exact rib numbers.

#### Clinical and Surgical Anatomy

- **Auscultation:** Because of the oblique plane of the fissure, the superior (and right middle) lobes are largely in contact with the upper anterolateral chest wall, while the inferior lobes are in contact with the posterior and inferior chest walls. A stethoscope must be placed anteriorly for the upper lobes and posteriorly for the lower lobes.
- **Anatomical Variations (Incomplete Fissures):** The completeness of the oblique fissure is highly variable.
  - The left oblique fissure is atypical (incomplete or absent) in 18% to 73% of individuals.
  - The right oblique fissure is atypical in 30% to 71% of individuals.
- **Surgical Implications:** Identifying an incomplete fissure is critical before performing a Lobectomy. Patients with incomplete fissures are highly prone to postoperative air leaks across the lung parenchyma and often require additional surgical stapling or pericardial sleeves to secure the margins.

#### Radiological Anatomy

- **Plain Radiography (X-Ray):** The oblique fissure is typically visible on a lateral chest radiograph.
- **Computed Tomography (CT):** On high-resolution CT scans, the oblique fissure appears as a distinct curvilinear band or avascular line passing from the lateral aspect of the costal surface inward toward the hilum.

> [!warning] Diagram Alert
> surface projection and anatomical course of the oblique fissure on the lateral and medial views of the lungs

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
