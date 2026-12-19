---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 609
---

# Femoral Nerve

### Root Value and Formation
The **Femoral nerve** is the largest branch of the [[lumbar plexus]]. It is formed within the substance of the psoas major muscle in the abdomen. 
*   **Root Value:** Dorsal divisions of the ventral primary rami of the **L2, L3, and L4** segments of the spinal cord.

### Course and Relations
**In the Abdomen:**
*   It emerges at the lateral border of the psoas major muscle.
*   It passes downwards in the groove between the psoas major and iliacus muscles, lying deep to the iliac fascia.

**Entry into the Thigh:**
*   It enters the anterior compartment of the thigh by passing deep to the [[inguinal ligament]].
*   It lies **lateral to the femoral sheath** and is *not* considered a content of the sheath because it passes behind the fascia iliaca.

**Termination:**
*   Approximately 2.5 cm distal to the inguinal ligament, the nerve terminates by dividing into an **anterior (superficial) division** and a **posterior (deep) division**.
*   The two divisions are separated by the passage of the lateral circumflex femoral artery.

> [!warning] Diagram Alert
> schematic representation of the formation course and branches of the femoral nerve from the abdomen to the lower limb

### Branches and Distribution
The branches of the femoral nerve supply the muscles of the anterior compartment of the thigh, the skin over the anterior and medial thigh, and the medial side of the leg and foot.

**Branches from the Main Trunk (Before Division):**
*   **Muscular:** Supplies the iliacus muscle (in the abdomen) and the pectineus muscle. The branch to the pectineus arises just above the inguinal ligament and passes behind the femoral sheath to reach the muscle.

| Branch Type | Anterior (Superficial) Division | Posterior (Deep) Division |
| :--- | :--- | :--- |
| **Muscular** | Sartorius muscle | [[quadriceps femoris]] (Rectus femoris, Vastus lateralis, Vastus medialis, Vastus intermedius), Articularis genu. |
| **Cutaneous** | Intermediate cutaneous nerve of thigh, Medial cutaneous nerve of thigh. | [[saphenous nerve]] (the longest cutaneous nerve; supplies the skin of the medial side of the leg and medial border of the foot up to the ball of the big toe). |
| **Articular** | None | Hip joint (via the branch to the rectus femoris) and Knee joint (via branches to the vasti muscles). |
| **Vascular** | None | Sympathetic fibers supplied to the femoral artery. |

### Clinical Anatomy
*   **Femoral Nerve Injury:** A lesion to the femoral nerve (e.g., from penetrating groin wounds) results in the paralysis of the quadriceps femoris muscle. The primary motor deficit is a **loss of knee extension**. Sensory deficits occur on the anterior and medial aspects of the thigh, as well as the medial side of the leg and foot (along the saphenous nerve distribution).
*   **Patellar Tendon Reflex (Knee Jerk):** Tapping the ligamentum patellae stretches the muscle spindles in the quadriceps femoris. The afferent and efferent impulses travel via the femoral nerve. This reflex predominantly tests the integrity of the **L3 and L4** spinal cord segments.
*   **Referred Pain:** Because the femoral nerve supplies both the hip joint and the knee joint, pathological pain originating in the hip can be referred to the knee, and vice versa.
*   **Saphenous Nerve Entrapment/Injury:** As the saphenous nerve exits the adductor canal, it can be subjected to entrapment neuropathy. Additionally, during coronary bypass surgery when the great saphenous vein is harvested from the medial leg, the intimately related saphenous nerve is at high risk of iatrogenic injury, leading to numbness along the medial leg and foot.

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
