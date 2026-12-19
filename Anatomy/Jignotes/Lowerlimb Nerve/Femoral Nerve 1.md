---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 861
---
# Femoral Nerve 1

### Root Value
The femoral nerve is the largest branch of the lumbar plexus and serves as the primary nerve of the anterior compartment of the thigh. 
*   **Root value:** Dorsal divisions of the ventral primary rami of **L2, L3, and L4** segments of the spinal cord.

### Origin and Course
*   **In the Abdomen:** The nerve emerges at the lateral border of the psoas major muscle within the abdomen. It courses downwards and forwards, lying in the groove between the psoas major and the iliacus muscles.
*   **Entering the Thigh:** It enters the anterior thigh by passing *deep* to the inguinal ligament. 
*   **Relation to Femoral Sheath:** The nerve lies lateral to the femoral artery and is explicitly *not* a content of the [[femoral sheath]] because its formation occurs deep to the fascia iliaca.
*   **Termination:** Approximately 2.5 cm below the inguinal ligament, it terminates by splitting into an anterior (superficial) division and a posterior (deep) division. These two divisions are separated by the lateral circumflex femoral artery.

> [!warning] Diagram Alert
> anatomical course of the femoral nerve from the lumbar plexus to its terminal branches in the thigh

### Branches and Distribution
**1. Branches in the Abdomen and Groin:**
*   **Muscular:** Supplies the **iliacus** muscle while still in the abdomen.
*   **Muscular:** Just superior to the inguinal ligament, it gives off a branch to the **pectineus** muscle. This branch uniquely passes behind the femoral sheath to reach the anterior surface of the muscle.

**2. Terminal Divisions in the Thigh:**

| Division | Muscular Branches | Cutaneous Branches | Articular & Vascular Branches |
| :--- | :--- | :--- | :--- |
| **Anterior Division** | Sartorius | Intermediate cutaneous nerve of thigh; Medial cutaneous nerve of thigh | None |
| **Posterior Division** | [[quadriceps femoris]] (Rectus femoris, Vastus lateralis, Vastus medialis, Vastus intermedius); Articularis genu | [[saphenous nerve]] (supplies skin on the medial side of the leg and medial border of the foot up to the ball of the big toe) | **Articular:** Hip joint (via branch to rectus femoris); Knee joint (via branches to the vasti).<br>**Vascular:** Sympathetic fibers to the femoral artery. |

*Mnemonic to remember the muscles supplied by the Femoral Nerve:* 
**I** **P**refer **S**trong **Q**uads **A**lways!
*   **I**liacus
*   **P**ectineus
*   **S**artorius
*   **Q**uadriceps femoris
*   **A**rticularis genu

### Clinical Anatomy
*   **Femoral Nerve Injury:** The nerve can be damaged by penetrating wounds in the groin or pelvic fractures. 
    *   *Motor Deficit:* Paralysis of the quadriceps femoris muscle results in a profound inability to extend the knee joint against gravity, causing severe buckling of the knee during walking.
    *   *Sensory Deficit:* Loss of cutaneous sensation over the anterior and medial aspects of the thigh, as well as along the medial side of the leg and foot (due to saphenous nerve involvement).
*   **Clinical Testing:** The integrity of the femoral nerve is routinely assessed by eliciting the patellar tendon reflex (knee jerk). Tapping the ligamentum patellae triggers quadriceps contraction, specifically testing spinal cord segments **L3 and L4**.
*   **Saphenous Nerve Entrapment:** The saphenous nerve is the longest cutaneous branch of the femoral nerve. It can be entrapped as it exits the adductor canal, leading to sharp pain and paresthesia along the medial knee and leg. It is also at high risk of iatrogenic injury during great saphenous vein harvesting for coronary bypass grafting.

### Surface Marking
The proximal portion of the femoral nerve can be marked on the surface of the thigh by joining two distinct points:
1.  **Point 1:** 1.2 cm lateral to the midinguinal point (the exact midpoint between the anterior superior iliac spine and the pubic symphysis).
2.  **Point 2:** 2.5 cm vertically inferior to Point 1, representing the location where the nerve bifurcates into its anterior and posterior divisions.

---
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
