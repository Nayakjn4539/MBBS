---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 892
---

# Gluteus Minimus

### Gluteus Minimus: Anatomical Overview

The gluteus minimus is the smallest, deepest, and most anterior of the three gluteal muscles. It is a fan-shaped muscle located in the gluteal region, lying immediately deep to the [[gluteus medius]] and completely covered by it. 

#### Origin and Insertion
The muscle spans from the external surface of the pelvis to the proximal femur, playing a crucial role in the movement and stabilization of the lower limb.

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the gluteal surface (outer surface) of the ilium, specifically between the anterior and inferior gluteal lines. It also takes origin from the margin of the greater sciatic notch. |
| **Insertion** | The fibers converge inferiorly and laterally to form a tendon that inserts into the ridge on the anterior surface of the greater trochanter of the femur. It also gives a fibrous expansion to the capsule of the [[hip joint]]. |

> [!warning] Diagram Alert
> posterior and lateral view of the hip bone and proximal femur highlighting the origin on the ilium and the insertion on the greater trochanter of the gluteus minimus muscle

#### Neurovascular Supply
*   **Nerve Supply:** It is innervated by the superior gluteal nerve (root values L4, L5, S1).
*   **Arterial Supply:** Blood supply is predominantly provided by the deep branch of the superior gluteal artery, with distal contributions from the trochanteric anastomosis.

#### Actions and Functions
The gluteus minimus works synergistically with the gluteus medius to perform several vital functions for locomotion and stability:
1.  **Abduction:** It is a powerful abductor of the thigh at the hip joint.
2.  **Medial Rotation:** The anterior fibers of the gluteus minimus medially (internally) rotate the extended thigh at the hip joint.
3.  **Pelvic Stabilization:** During the single-limb support phase of the gait cycle (walking or running), it stabilizes the pelvis by preventing the unsupported side of the pelvis from dropping or sagging. 

> **Mnemonic for Gluteus Minimus & Medius Actions:** 
> "**Min**imus and **Med**ius **A**bduct and **M**edially rotate, to **M**inimize pelvic drop!"

#### Clinical Anatomy

*   **Positive Trendelenburg Sign:** If the superior gluteal nerve is injured (e.g., during misplaced intramuscular injections or pelvic fractures), the gluteus minimus and medius become paralyzed. When the patient stands on the affected limb, the pelvis drops on the opposite, unsupported side. This clinical finding is known as a positive Trendelenburg sign.
*   **Gait Abnormalities:** 
    *   *Lurching Gait:* In unilateral paralysis, the patient leans the trunk laterally over the affected side during the stance phase to maintain balance and clear the opposite foot off the ground.
    *   *Waddling Gait:* Bilateral paralysis of these muscles results in a side-to-side "waddling" or "duck-like" gait.
*   **Intramuscular Injections:** Intramuscular injections in the gluteal region must be given in the *upper lateral (superolateral) quadrant*. This placement utilizes the bulk of the gluteus medius and gluteus minimus muscles for drug absorption while safely avoiding the sciatic nerve and inferior gluteal vessels located in the lower and medial quadrants.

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
