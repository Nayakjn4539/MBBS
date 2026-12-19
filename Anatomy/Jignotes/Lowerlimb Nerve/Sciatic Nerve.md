---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 869
---

# Sciatic Nerve

### Origin and Root Value
The sciatic nerve is the thickest and largest nerve in the human body. It is the major terminal branch of the Lumbosacral plexus. 
*   **Root Value:** Ventral rami of **L4, L5, S1, S2, S3**.
*   **Components:** It consists of two distinct parts enclosed in a common epineural sheath:
    1.  **Tibial part:** Formed by the ventral divisions of the anterior primary rami of L4, L5, S1, S2, S3.
    2.  **Common peroneal part:** Formed by the dorsal divisions of the anterior primary rami of L4, L5, S1, S2.

### Course and Relations
The nerve has a long and extensive course from the pelvis down to the lower limb. 

> [!warning] Diagram Alert
> Map showing the course of the sciatic nerve from the pelvis through the gluteal region and back of the thigh, terminating at the popliteal fossa

*   **In the Pelvis:**
    *   The nerve is formed on the anterior surface of the piriformis muscle under the pelvic fascia.
*   **In the Gluteal Region:**
    *   **Exit:** It enters the gluteal region by passing through the greater sciatic foramen, strictly **below the piriformis muscle**.
    *   **Position:** It runs downwards between the greater trochanter of the femur and the ischial tuberosity. 
    *   **Superficial Relations (Behind the nerve):** It is covered completely by the massive gluteus maximus muscle.
    *   **Deep Relations (In front of the nerve):** From superior to inferior, it rests successively on the superior gemellus, tendon of obturator internus, inferior gemellus, quadratus femoris, and the adductor magnus.
*   **In the Back of the Thigh:**
    *   It enters the posterior compartment of the thigh at the lower border of the gluteus maximus.
    *   It descends directly on the posterior surface of the adductor magnus muscle.
    *   It is crossed obliquely from medial to lateral by the long head of the biceps femoris, which separates it from the superficial fascia and skin. 

### Termination
The sciatic nerve typically terminates at the superior angle of the popliteal fossa by dividing into its two major branches:
1.  **[[Tibial nerve]]** 
2.  **[[Common peroneal nerve]]**
*(Note: In some individuals, this division can occur at a higher level in the posterior thigh or even within the pelvis).*

### Blood Supply
The sciatic nerve is accompanied and supplied by a thin artery, the **sciatic artery** (a branch of the inferior gluteal artery). Developmentally, this is a remnant of the axial artery of the lower limb.

### Branches and Distribution
The sciatic nerve gives off no branches in the gluteal region. All its muscular branches are distributed in the posterior compartment of the thigh.

| Part of Sciatic Nerve | Muscles Supplied | Action Facilitated |
| :--- | :--- | :--- |
| **Tibial Part** | Semitendinosus, Semimembranosus, Long head of biceps femoris, Ischial (hamstring) part of adductor magnus | Flexion of the knee, extension of the hip joint. |
| **Common Peroneal Part** | Short head of biceps femoris | Flexion of the knee joint. |

*Note: The muscles of the posterior thigh are collectively known as the Hamstring muscles.*

### Clinical Anatomy
*   **Intramuscular Injections and Nerve Injury:** 
    Intramuscular injections must always be given in the **upper lateral quadrant** of the gluteal region to avoid hitting the sciatic nerve. If an injection is mistakenly given in the lower medial quadrant, the sciatic nerve can be severely damaged, leading to paralysis and sensory loss.
    > [!warning] Diagram Alert
> Gluteal region divided into quadrants showing the safe upper lateral quadrant for intramuscular injections to avoid the sciatic nerve
*   **Sciatica:** 
    Characterized by shooting, burning pain along the cutaneous distribution of the sciatic nerve and its terminal branches (buttock, back of thigh, lateral side of leg, and dorsum of foot). It is usually caused by the compression or irritation of nerve roots (L4, L5, S1) due to a herniated or prolapsed lumbar intervertebral disc. 
*   **Piriformis syndrome:** 
    Condition where the sciatic nerve gets compressed by a tight or hypertrophied piriformis muscle in the gluteal region, leading to localized buttock pain and sciatica-like symptoms.
*   **Sleeping Foot:** 
    Between the lower border of the quadratus femoris and the upper border of the adductor magnus, the sciatic nerve lies directly against the posterior surface of the femur. Sitting on the edge of a hard chair or bed can compress the nerve against the bone, causing temporary numbness in the leg and foot.
*   **Complete Section of the Sciatic Nerve:**
    *   **Motor Loss:** Loss of all hamstring muscles, dorsiflexors, plantar flexors, and evertors of the foot, along with the intrinsic muscles of the sole. This results in profound weakness, inability to flex the knee, and a characteristic **foot drop** (due to loss of anterior compartment muscles supplied by the common peroneal nerve).
    *   **Sensory Loss:** Loss of sensation on the back of the leg, lateral side of the leg, sole, and most of the dorsum of the foot. (Sensation on the medial side of the leg and medial border of the foot remains intact as it is supplied by the saphenous nerve, a branch of the femoral nerve).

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
