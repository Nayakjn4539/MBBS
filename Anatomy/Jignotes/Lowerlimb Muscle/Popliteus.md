---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 913
---

# Popliteus

### Popliteus Muscle
**Muscle Group:** Deep group of muscles in the posterior compartment of the leg (calf).

#### Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | • Lateral surface of the lateral condyle of the femur (specifically the anterior part of the popliteal groove).<br>• Posterior horn of the [[Lateral meniscus]].<br>• Fibular collateral ligament and the arcuate popliteal ligament. |
| **Insertion** | • Triangular area on the posterior surface of the proximal shaft of the tibia, situated strictly *above* the soleal line. |

*(Note: The tendinous origin of the popliteus is intracapsular but extrasynovial. It pierces the posterior portion of the fibrous capsule of the knee to exit the joint cavity).*

> [!warning] Diagram Alert
> A posterior view of the knee joint showing the origin course and insertion of the popliteus muscle along with its relation to the lateral meniscus and soleal line of the tibia

#### Nerve Supply
*   **[[Tibial nerve]]** (Root value: L4, L5, S1). 
*   The nerve branch arises within the popliteal fossa and enters the muscle from its posterior (superficial) surface.

#### Actions
1.  **Unlocking the Knee:** It is the primary muscle responsible for unlocking the fully extended (locked) knee, a crucial action that initiates knee flexion.
    *   *When the foot is planted on the ground (weight-bearing):* It laterally rotates the femur on the fixed tibia.
    *   *When the foot is off the ground (swing phase):* It medially rotates the tibia on the fixed femur.
2.  **Meniscal Protection:** Because of its attachment to the lateral meniscus, it retracts the meniscus backward at the onset of knee flexion, preventing the cartilage from being trapped and crushed between the moving femoral and tibial condyles.
3.  **Knee Flexion:** Acts as a weak flexor of the [[Knee joint]].

#### Key Anatomical Relations
*   **Floor of the Popliteal Fossa:** The popliteus muscle covers the posterior aspect of the knee joint and forms the lower portion of the floor of the [[Popliteal fossa]].
*   **Vascular Bifurcation Point:** The popliteal artery and vein descend longitudinally across the posterior surface of the muscle. The popliteal artery terminates exactly at the **lower border** of the popliteus muscle by bifurcating into the anterior and posterior tibial arteries.
*   **Popliteus Bursa (Subpopliteal Recess):** A synovial bursa lies between the tendon of the popliteus and the lateral condyle of the tibia. This bursa communicates directly with the synovial cavity of the knee joint.

#### Clinical Anatomy
*   **Popliteus Tendinitis:** Commonly seen in long-distance runners (especially those running downhill). It presents as localized pain and tenderness on the posterolateral aspect of the knee due to friction and overuse of the popliteus tendon.
*   **Knee Locking/Unlocking Dysfunction:** Paralysis or traumatic disruption of the popliteus muscle (or tibial nerve injury) compromises the ability to efficiently "unlock" the extended knee, resulting in a stiff, mechanically inefficient gait. 
*   **Lateral Meniscus Tears:** Due to the direct fascial connection between the popliteus and the lateral meniscus, severe twisting injuries that avulse the popliteus tendon can concurrently tear the posterior horn of the lateral meniscus.

#### Mnemonics
*   **"Pop" the Lock:** The **Pop**liteus is the muscle that **Pops** (unlocks) the locked knee to initiate flexion.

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
