---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 954
---

# Avascular Necrosis

### Avascular Necrosis (Osteonecrosis)

#### Pathogenesis and Vascular Anatomy
*   Avascular necrosis develops when there is a disruption in the blood supply to the bone, resulting in ischemic bone infarcts.
*   The condition most frequently involves areas of the skeletal system characterized by an end-arterial circulation.
*   Infarctions primarily localize to the medulla of the long bone at the level of the diaphysis.
*   **Vascular Dynamics:** The penetrating nutrient arteries specifically supply the sinusoids of the medulla and the inner cortex. Consequently, the outer cortex is spared and remains relatively unaffected because it is sustained by a separate [[Pelvic Blood Vessels#Collateral Circulation|collateral circulation]]. 
*   **Etiological Associations:** The chronic form of [[fat embolism]] is a notable cause, triggering focal ischemic necrosis throughout the skeletal system.

#### Common Anatomical Sites
*   Head of femur.
*   Tibia.
*   Humerus.

> **Mnemonic:** To remember the common bones affected by avascular necrosis (especially secondary to fat embolism), use **F**at **H**its **T**he Bone!
> **F** = Head of femur
> **H** = Humerus
> **T** = Tibia

#### Morphologic Features

**Gross Appearance (Macroscopic)**
*   The infarcted region typically presents as a distinctly wedge-shaped area of [[infarction]].
*   This wedge is characteristically located in the subchondral bone, immediately beneath the convex surface of the joint.
*   Despite the underlying necrosis, the overlying cartilage and the cortex of the long bones remain structurally intact and visibly unaffected.
*   The structural compromise from these infarcts makes the involved bone highly susceptible to [[pathological fractures]].

**Microscopic Appearance**
*   Histological examination of the infarcted medulla reveals the pathognomonic presence of saponified marrow fat.

> [!warning] Diagram Alert
> Cross-section of a long bone joint showing a wedge-shaped subchondral infarct with preserved overlying articular cartilage and cortical bone

#### Tissue Involvement Summary

| Tissue / Structure | Involvement in Osteonecrosis | Pathophysiological Basis |
| :--- | :--- | :--- |
| **Medulla / Inner Cortex** | Severely affected (infarction) | Relies on penetrating nutrient arteries which are compromised. |
| **Outer Cortex** | Spared / Unaffected | Sustained and protected by robust collateral circulation. |
| **Subchondral bone** | Wedge-shaped infarction | Subject to vulnerable end-arterial circulation. |
| **Overlying Cartilage** | Spared / Unaffected | Nutrition is not primarily dependent on the compromised subchondral blood supply. |
| **Marrow fat** | Necrotic | Undergoes breakdown to form saponified marrow fat. |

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
