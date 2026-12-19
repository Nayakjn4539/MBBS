---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 930
---

# Calcaneocuboid Joint

The calcaneocuboid joint is a critical articulation in the hindfoot that connects the heel to the midfoot. Together with the talonavicular joint, it forms the functional unit known as the transverse tarsal joint (Chopart's joint). 

#### Type of Joint
*   **Classification:** It is a **synovial joint** of the **saddle (sellar) variety** (biaxial joint).
*   **Synovial Cavity:** The joint cavity is separate and distinct; it does *not* communicate with the synovial cavities of other adjacent tarsal articulations.

#### Articular Surfaces
*   **Proximal Surface:** The anterior (distal) surface of the [[calcaneus]].
*   **Distal Surface:** The posterior (proximal) surface of the [[cuboid]].
*   **Shape:** The opposed articulating surfaces are reciprocally **concavo-convex**, allowing them to interlock securely.

> [!warning] Diagram Alert
> sagittal section and plantar view of the foot showing the ligaments of the calcaneocuboid joint

#### Ligaments of the Calcaneocuboid Joint

The stability of the calcaneocuboid joint relies heavily on its robust ligamentous support, particularly on the plantar aspect, which sustains the arches of the foot.

| Ligament | Attachments and Features |
| :--- | :--- |
| **Fibrous Capsule** | Encloses the joint completely. It is thickened dorsally to form the **dorsal calcaneocuboid ligament**. |
| **Bifurcate Ligament** | A Y-shaped band. Its lateral limb (the **calcaneocuboid ligament**) attaches to the dorsal surface of the cuboid, reinforcing the joint superiorly. |
| **Long Plantar Ligament** | The longest ligament in the tarsus. It spans superficially from the plantar surface of the calcaneus to the cuboid and extends further to the bases of the lateral metatarsals. |
| **Short Plantar Ligament** | Also known as the **plantar calcaneocuboid ligament**. It lies deep to the long plantar ligament, extending from the anterior tubercle of the calcaneus to the plantar surface of the cuboid, just behind its bony ridge. |

**Mnemonic to remember the ligaments supporting the Calcaneocuboid joint:**
**"C**ats **B**ite **L**ong **S**nakes"
*   **C**apsular (Dorsal calcaneocuboid)
*   **B**ifurcate (lateral limb)
*   **L**ong plantar
*   **S**hort plantar

#### Movements and Biomechanics
*   The calcaneocuboid joint functions synchronously with the talonavicular joint to produce the complex motions of the foot.
*   **Inversion and Eversion:** The joint's primary function is to participate in the combined movements of inversion and eversion of the foot. 
*   **Coupled Mechanics:** Because of the saddle shape of the articular surfaces:
    *   **Medial movement** of the forefoot is mechanically coupled with lateral rotation and adduction (contributing to **inversion**).
    *   **Lateral movement** of the forefoot is mechanically coupled with medial rotation and abduction (contributing to **eversion**).

#### Applied Anatomy and Clinical Significance
*   **Lateral Longitudinal Arch:** The calcaneocuboid joint is the primary or *main joint* of the [[lateral longitudinal arch]] of the foot. It is designed to transmit body weight and thrust safely to the ground.
*   **Chopart's Joint Line:** Clinically and surgically, the calcaneocuboid and talonavicular joints together create a transverse plane across the foot called Chopart's joint line. This acts as a surgical demarcation line for midtarsal amputations.
*   **Stability:** The interlocking saddle geometry combined with the immensely strong short and long plantar ligaments makes isolated dislocations of this joint extremely rare.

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
