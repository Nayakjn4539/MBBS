---
status: pending
tags: []
subject: Physiology
topic: Image-Forming Mechanism Of Eye
up: 1414
---

# Astigmatism

**Definition and Pathophysiology**
* Astigmatism is a common refractive error of the eye in which the visual image in one plane comes to focus at a different distance from that of the plane at right angles.
* **Primary Cause:** It typically results from an excessive or asymmetrical curvature of the [[cornea]] in one plane compared to another. 
* **Analogy:** The shape of the corneal surface in an astigmatic eye resembles an egg lying sideways to the incoming light. The degree of curvature in the plane through the long axis of the egg is not nearly as great as the degree of curvature in the plane through the short axis.
* Because of this mismatched curvature, light rays fail to converge at a single focal point on the [[retina]], leading to blurred or distorted vision at all distances.

> [!warning] Diagram Alert
> illustration comparing a normal spherical cornea to an egg shaped astigmatic cornea with light rays focusing at multiple different focal points instead of a single point on the retina

**Clinical Diagnosis**
* **Parallel Black Bars Test:** Several clinical methods exist to determine the axis of the abnormal cylindrical component of the lens system of the eye. One standard method uses a chart of parallel black bars arranged at various angles (vertical, horizontal, and oblique).
* **Testing Procedure:**
  1. Various spherical lenses are placed in front of the astigmatic eye.
  2. A specific lens strength is found that brings one set of parallel bars into sharp focus, while the set of bars at right angles to these remain fuzzy.
  3. Based on the physical principles of optics, the axis of the out-of-focus cylindrical component is parallel to the bars that appear fuzzy.

**Treatment and Correction**
* **Optical Correction:** Astigmatism is corrected using a cylindrical lens.
* To properly correct the defect, both the axis and the strength of the required cylindrical lens must be precisely determined.
* **Refinement Process:** The examiner tries progressively stronger and weaker positive or negative cylindrical lenses, placing their axes in line with the out-of-focus bars, until the patient sees all the crossed bars with equal clarity. Once this is achieved, the prescription can be ground into the patient's corrective lenses.

**Mnemonic**
To remember the underlying defect and treatment for Astigmatism, use **CARC**:
* **C**urved **A**symmetrically: The cornea has unequal curvatures in different planes.
* **R**equires **C**ylinders: The condition is corrected using a cylindrical lens.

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
