---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 925
---

### Locking and Unlocking of the Knee Joint

The [[Knee joint]] is a complex hinge joint that permits flexion, extension, and a small degree of rotation. The mechanisms of locking and unlocking are crucial for maintaining a prolonged standing posture with minimal muscular energy expenditure and for initiating movements like walking and running.

#### Locking of the Knee Joint (Screw-Home Mechanism)
Locking is a mechanical phenomenon that occurs during the terminal stages of extension. It converts the lower limb into a solid, rigid pillar adapted for weight-bearing.

*   **Mechanism of Action:** 
    *   During the last 30 degrees of extension, the shorter lateral femoral condyle’s articular surface is completely "used up". 
    *   Because the medial femoral condyle has a longer anteroposterior articular dimension, it continues to glide backward.
    *   This discrepancy forces the femur to rotate **medially** around the lateral condyle (which acts as a fixed axis) to fully utilize the remaining medial articular surface. 
    *   *Note on Weight-Bearing:* If the foot is planted on the ground (closed kinetic chain), the femur rotates medially on the tibia. If the foot is free (open kinetic chain), the tibia rotates laterally on the femur.
*   **State of the Joint:** The joint reaches its *close-packed position*. It becomes completely rigid, and no further extension is possible.
*   **Ligamentous State:** All major ligaments of the knee (anterior and posterior cruciate ligaments, tibial and fibular collateral ligaments) are maximally taut and spiralized. 
*   **Muscle Responsible:** The locking movement is actively driven by the prolonged contraction of the [[Quadriceps femoris]], particularly its **vastus medialis** component.

> [!warning] Diagram Alert
> superior view of the tibial plateau showing the rotation of the femoral condyles during the screw-home mechanism of the knee

#### Unlocking of the Knee Joint
A fully extended and locked knee is completely rigid and cannot be flexed directly. It must first be "unlocked" by reversing the rotation that occurred during locking.

*   **Mechanism of Action:** 
    *   To initiate flexion, the locking rotation must be undone. 
    *   This requires **lateral rotation** of the femur on the fixed tibia (when standing) or **medial rotation** of the tibia on the femur (when the leg is free off the ground).
*   **Muscle Responsible:** Unlocking is actively produced by the contraction of the Popliteus muscle.
*   **Accessory Action of Popliteus:** As the popliteus contracts to laterally rotate the femur and unlock the knee, its attachment to the [[lateral meniscus]] retracts the posterior horn of the meniscus backward. This crucial action prevents the lateral meniscus from getting crushed between the articular surfaces of the femur and tibia during the ensuing flexion.

#### Summary Comparison Table

| Feature | Locking of the Knee | Unlocking of the Knee |
| :--- | :--- | :--- |
| **Phase of Movement** | Terminal stage of extension | Initial stage of flexion |
| **Bone Movement (Foot fixed)** | Medial rotation of femur on tibia | Lateral rotation of femur on tibia |
| **Bone Movement (Foot free)** | Lateral rotation of tibia on femur | Medial rotation of tibia on femur |
| **Primary Muscle** | *Vastus medialis* (of Quadriceps femoris) | *Popliteus* |
| **Joint Rigidity** | High (Close-packed position) | Low (Loose-packed position) |
| **Ligament Tension** | Taut (Cruciate & Collateral ligaments) | Relaxed / Slackened |

#### Funny & Easy to Remember Mnemonic
*   **"Vastus Medialis Locks, but Popliteus Pops the lock!"**
    *   **V**astus **M**edialis = **M**akes it locked.
    *   **P**opliteus = **P**ops it open (Unlocks).
*   **"L M F"** (for fixed foot): **L**ocking is **M**edial rotation of the **F**emur.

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
