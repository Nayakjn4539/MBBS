---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 909
---

# Triceps Surae

The triceps surae is a powerful muscle complex located in the superficial posterior compartment of the leg (the calf). It comprises three heads of origin provided by two major muscles: the two heads of the [[Gastrocnemius]] and the single head of the [[Soleus]]. These muscular heads fuse distally to form a thick, common tendon. The large size of this muscle group is a distinct human characteristic associated with upright bipedal posture and locomotion.

> [!warning] Diagram Alert
> posterior view of the superficial muscles of the calf showing the medial and lateral heads of gastrocnemius overlying the soleus merging into the tendo calcaneus

#### Origin, Insertion, and Innervation

| Muscle | Origin | Insertion | Nerve Supply |
| :--- | :--- | :--- | :--- |
| **Gastrocnemius (Medial head)** | Popliteal surface of the femur superior to the medial condyle | Unites with the tendon of the soleus to form the Tendo calcaneus (Achilles tendon), which inserts into the middle part of the posterior surface of the Calcaneum | [[Tibial nerve]] (S1, S2) |
| **Gastrocnemius (Lateral head)** | Lateral aspect of the lateral condyle of the femur | Unites with the tendon of the soleus to form the Tendo calcaneus | Tibial nerve (S1, S2) |
| **Soleus** | Posterior surface of the head and upper third of the shaft of the fibula, the soleal line, the middle third of the medial border of the tibia, and a tendinous arch spanning these bones | Unites with the tendon of the gastrocnemius to form the Tendo calcaneus | Tibial nerve (S1, S2) |

*Note: A small, vestigial muscle known as the plantaris lies between the gastrocnemius and soleus, but it is not classically considered a direct part of the triceps surae complex.*

#### Actions and Functional Significance

*   **Primary Action:** The triceps surae is the chief **plantar flexor** of the foot at the ankle joint. This movement provides the propulsive force for standing on the toes, walking, running, and jumping.
*   **Secondary Action:** Because the gastrocnemius crosses both the knee and the ankle joints, it also acts as a **flexor of the leg at the knee joint**. The soleus, however, only crosses the ankle joint.
*   **The "Gears" of Locomotion:** The functional contribution of each muscle differs based on their fiber composition. 
    *   The soleus is composed largely of slow-twitch, fatigue-resistant muscle fibers and acts as the **first gear** (essential for maintaining posture and for slow, steady walking). 
    *   The gastrocnemius contains a higher proportion of fast-twitch fibers and acts as the **second and third gears** (recruited for rapid, explosive, and forceful movements like sprinting and jumping).

#### Clinical Anatomy

*   **The "Peripheral Heart":** The soleus muscle contains large, valveless venous sinuses within its substance. The contraction of the soleus during movement forcefully pumps venous blood upwards against gravity, aiding venous return to the heart. For this reason, the soleus is clinically referred to as the peripheral heart.
*   **Tendo-Achilles Reflex (Ankle Jerk):** This deep tendon reflex is elicited by briskly tapping the tendo calcaneus while the foot is slightly dorsiflexed. It tests the integrity of the **S1 and S2** spinal segments and the tibial nerve. A normal response is a sudden, involuntary plantar flexion of the foot.
*   **Achilles Tendon Rupture:** The tendo calcaneus is the strongest and thickest tendon in the human body. Despite its strength, it is susceptible to inflammation (tendinitis) or complete mechanical rupture, most commonly seen in athletes undertaking sudden, forceful push-offs. A rupture leads to severe pain, a palpable gap above the heel, and a marked inability to plantar flex the foot against resistance.

#### Mnemonic
To easily remember the specific functional roles of the two main muscles making up the Triceps Surae, just look at their starting letters:
*   **S**oleus is for **S**trolling and **S**tanding (Postural control, first gear).
*   **G**astrocnemius is for **G**alloping and **G**o (Running, explosive power).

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
