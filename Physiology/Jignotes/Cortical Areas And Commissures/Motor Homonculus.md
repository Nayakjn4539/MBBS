---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1367
---

# Motor Homonculus

### Motor Homunculus

The [[Motor Homonculus#Motor Homunculus|motor homunculus]] (Latin for "little man") is a distorted, topographical map representing the anatomical distribution of the body's musculature across the [[primary motor cortex]]. It visually depicts how different motor functions are mapped and controlled by specific cortical areas.

#### Location and Origin
*   **Anatomical Site:** The motor homunculus is mapped along the precentral gyrus of the frontal lobe.
*   **Discovery:** It was extensively mapped by neurosurgeons Wilder Penfield and Theodore Rasmussen by applying electrical stimulation to different areas of the motor cortex in conscious human patients during neurosurgery and observing the resulting muscle contractions.

#### Principle of Proportional Representation
The most defining feature of the motor homunculus is its disproportionate representation of body parts:
*   The size of the cortical area devoted to a specific body part is **not** proportional to the physical size or muscle mass of that body part.
*   Instead, the cortical area is proportional to the **complexity, precision, and fine motor skill** required by the muscles in that region.
*   **Highly Represented Areas:** More than half of the entire primary motor cortex is dedicated to controlling the muscles of the hands (especially the thumb) and the muscles of speech (face, lips, vocalization, and tongue) due to the highly intricate and deliberate movements they perform.
*   **Minimally Represented Areas:** Areas requiring less precise control, such as the trunk and proximal limbs, possess significantly smaller cortical representation.

#### Topographical Organization (Medial to Lateral)
The body is represented in an inverted fashion along the precentral gyrus, starting from the medial surface (dipping into the longitudinal fissure) and extending outward and downward along the lateral surface toward the Sylvian fissure:

| Cortical Region | Body Part Represented | Functional Focus |
| :--- | :--- | :--- |
| **Medial Surface (Longitudinal Fissure)** | Toes, Foot, and Leg | Posture and gross motor movements of the lower extremity. |
| **Superior / Apex** | Trunk | Core stability and gross axial movements. |
| **Midportion (Lateral Surface)** | Arm, Forearm, and Hand | Highly expanded area, particularly for the fingers and thumb, enabling fine motor skills and grasping. |
| **Inferior (Near Sylvian Fissure)** | Face, Lips, Jaw, and [[Tongue]] | Extremely large representation enabling complex movements required for [[mastication]], swallowing, vocalization, and facial expression. |

> **Mnemonic for Medial-to-Lateral Organization:**
> **L**egs **T**end to **A**lways **F**ace **M**edial-out
> (**L**egs & feet [medial] → **T**runk → **A**rms & hands → **F**ace → **M**outh & tongue [lateral])

> [!warning] Diagram Alert
> A coronal section of the precentral gyrus showing the distorted motor homunculus draped over the cortex, illustrating the massive hand and face areas on the lateral surface and the leg/foot dipping into the medial longitudinal fissure

#### Functional and Clinical Significance
*   **Pattern Generation:** Point stimulation of the motor cortex rarely causes the contraction of a single isolated muscle. Instead, it excites a specific "pattern" of separate muscles, contributing to a coordinated direction and strength of movement. 
*   **Lesion Localization:** Understanding the motor homunculus is critical in clinical neurology to localize central nervous system lesions (e.g., [[Stroke and Rheumatic Heart Disease|stroke]], brain tumor). 
    *   *Example:* A stroke affecting the anterior cerebral artery (supplying the medial cortex) will predominantly cause contralateral leg weakness or paralysis.
    *   *Example:* A stroke affecting the middle cerebral artery (supplying the lateral cortex) will predominantly cause contralateral face and arm weakness or paralysis, often accompanied by [[aphasia]] if the dominant hemisphere is involved.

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
