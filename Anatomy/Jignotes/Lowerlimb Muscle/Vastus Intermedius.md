---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 883
---

# Vastus Intermedius

The vastus intermedius is a deep, powerful muscle located in the anterior compartment of the thigh. It is one of the four constituent muscles of the [[Quadriceps femoris]] group, serving as a primary extensor of the leg. Unlike the rectus femoris, which crosses both the hip and knee joints, the vastus intermedius only crosses the knee joint. 

> [!warning] Diagram Alert
> Anterior view of the femur showing the origin of the vastus intermedius muscle on the femoral shaft and its deep relationship with the other quadriceps muscles

#### Anatomical Attachments

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Upper three-fourths of the anterior and lateral surfaces of the shaft of the femur, and the lower part of the lateral intermuscular septum. |
| **Insertion** | Base of the [[Patella]] via the deep part of the quadriceps tendon, and the lateral condyle of the tibia. |

**Detailed Origin:**
*   The muscle arises predominantly from the extensive anterior and lateral surfaces of the proximal two-thirds to three-fourths of the femoral shaft.
*   It also takes origin from the lower portion of the lateral intermuscular septum.

**Detailed Insertion:**
*   The muscle fibers travel downwards and end in an aponeurosis on the anterior surface of the muscle.
*   This aponeurosis forms the deep lamina of the quadriceps femoris tendon, ultimately inserting into the base of the patella and the lateral condyle of the tibia.

#### Relations and Topography
The vastus intermedius occupies the deepest plane among the anterior thigh muscles and has several key anatomical relationships:
*   **Superficial:** It is almost completely covered by the other components of the quadriceps femoris (especially the rectus femoris). 
*   **Lateral:** A small portion of the muscle becomes superficial just behind the vastus lateralis.
*   **Medial:** It appears structurally inseparable from the adjacent vastus medialis; however, a narrow cleft extending upwards from the medial border of the patella generally separates the two muscles.
*   **Inferior/Distal:** Just inferior to the vastus intermedius, a small muscle called the *articularis genu* arises from the anterior femur. 

#### Nerve Supply
*   The vastus intermedius is innervated by the posterior division of the [[Femoral nerve]].
*   The nerve fibers to this muscle originate from the L2, L3, and L4 spinal segments. 

#### Blood Supply
The vascular supply of the vastus intermedius is rich and comes from multiple sources:
*   **Lateral artery:** Arises from the artery of the quadriceps.
*   **Medial artery:** Arises directly from the profunda femoris artery (deep artery of the thigh).
*   *Anastomotic network:* These arteries form an extensive anastomotic network deep to the muscle, which supplies the suprapatellar bursa and the articularis genus muscle, and can act as a collateral pathway if the main femoral artery is occluded.

#### Actions
*   **Knee Extension:** As a major component of the quadriceps, the vastus intermedius is a powerful extensor of the [[Knee joint]]. It functions synergistically with the vastus lateralis, vastus medialis, and rectus femoris to straighten the leg during activities such as standing up from a chair, walking, and running.

#### Mnemonic for the Quadriceps Muscles
To remember the four muscles of the quadriceps and their superficial-to-deep arrangement:
**"Really Valiant Victors Vanquish"**
*   **R**ectus femoris (most superficial)
*   **V**astus lateralis (lateral)
*   **V**astus medialis (medial)
*   **V**astus intermedius (deepest, underneath rectus femoris)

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
