---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 910
---

# Gastrocnemius

### Gastrocnemius Muscle 

The gastrocnemius is a large, powerful, two-headed superficial muscle located in the posterior compartment of the leg. Together with the soleus muscle, it forms the fleshy prominence of the calf, which is highly developed in humans to support an upright posture and bipedal locomotion.

> [!warning] Diagram Alert
> origin insertion and bellies of the gastrocnemius muscle

#### Attachments

The gastrocnemius crosses two major joints: the [[Knee joint]] and the ankle joint. 

**Origin (Proximal Attachment)**
The muscle arises via two heads from the lower end of the femur:
*   **Lateral Head:** Arises from the lateral surface of the lateral condyle of the femur.
*   **Medial Head:** Arises from the popliteal surface of the femur just above the medial condyle.

**Insertion (Distal Attachment)**
*   The muscle fibers of both heads unite and form a wide aponeurosis that merges with the tendon of the soleus muscle.
*   Together, they form the thick **Tendocalcaneus** (Achilles tendon), which inserts into the middle part of the posterior surface of the calcaneum.

#### Nerve Supply and Actions

| Feature | Description |
| :--- | :--- |
| **Nerve Supply** | **[[Tibial nerve]]** (Root value: S1, S2) |
| **Action at Ankle** | Powerful plantar flexion of the foot |
| **Action at Knee** | Flexion of the leg |

*   **Role in Locomotion:** During walking and running, the gastrocnemius acts like the "second and third gears" to provide rapid, propulsive force, whereas the underlying soleus acts as the "first gear".

#### Anatomical Relations and Special Features

*   **Popliteal Fossa Boundaries:** The medial and lateral heads of the gastrocnemius form the inferomedial and inferolateral boundaries of the **[[Popliteal fossa]]**, respectively.
*   **Associated Sesamoid Bone:** A small sesamoid bone called the **Fabella** is often present within the tendinous origin of the lateral head of the gastrocnemius.
*   **Associated Bursae:** 
    *   A bursa (Brodie's bursa) lies deep to the medial head of the gastrocnemius and frequently communicates with the cavity of the knee joint.
    *   This bursa also lies deep to the semimembranosus muscle.

#### Clinical Anatomy

*   **Testing the Muscle:** The gastrocnemius and soleus can be clinically evaluated by asking the patient to stand on their toes (plantar flexion against gravity). The fleshy bellies become highly prominent during this action.
*   **Tendo-Achilles Reflex (Ankle Jerk):** Tapping the tendocalcaneus elicits a reflex plantar flexion of the foot. This reflex tests the integrity of the S1 and S2 spinal segments and the tibial nerve.

> **Mnemonic for Calf Muscle Function:** 
> *Think of the calf muscles as a car's transmission during a race!*
> **S**oleus = **S**low and Steady (**First gear**, postural control).
> **G**astrocnemius = **G**as to **G**o! (**Second & Third gears**, explosive sprinting and jumping).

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
