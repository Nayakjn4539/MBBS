---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 788
---

# Medial Longitudinal Arch

### Formation and Bony Components
The medial longitudinal arch of the foot is higher, more mobile, and more resilient than the lateral longitudinal arch. It forms the primary shock-absorbing structure of the foot.

*   **Bones forming the arch:** It is composed of the medial half of the [[Calcaneus]], the [[Talus]], the navicular, the three cuneiform bones (medial, intermediate, and lateral), and the first, second, and third metatarsal bones. 
*   **Anterior Pillar:** Formed by the heads of the first, second, and third metatarsal bones. The first metatarsal head has two sesamoid bones that transmit double the amount of body weight to the ground compared to the other metatarsals.
*   **Posterior Pillar:** Formed by the medial tubercle of the calcaneus.
*   **Summit (Keystone):** The superior articular surface of the body of the talus forms the highest point or keystone of the arch.

*Mnemonic to remember the bones of the Medial Longitudinal Arch:*
**C**razy **T**om **N**ever **C**ooks **3** **M**eals 
(**C**alcaneus, **T**alus, **N**avicular, **C**uneiforms, **M**etatarsals [first **3**])

> [!warning] Diagram Alert
> Line drawing showing the bones forming the medial longitudinal arch of the foot with its anterior and posterior pillars, emphasizing the talus as the keystone

### Joints Involved
The major joints participating in the medial longitudinal arch include:
*   Talocalcaneonavicular joint
*   Cuneonavicular joint 
*   Tarsometatarsal joints (first, second, and third)
*   Intermetatarsal joints 

### Factors Maintaining the Arch
The medial longitudinal arch is maintained by a combination of bony shapes, ligaments, and muscular actions working together as tie beams and slings.

#### 1. Bony Factors (Keystone mechanism)
*   The wedge-shaped arrangement of the bones, particularly the talus, provides structural stability.
*   The sustentaculum tali of the calcaneus provides a bony shelf that directly supports the talus from below.

#### 2. Intersegmental Ties (Ligaments)
Ligaments bind the bony segments together to prevent the arch from collapsing.
*   **Spring ligament (Plantar calcaneonavicular ligament):** This is the single most important major ligament supporting the head of the talus from below as it articulates with the navicular bone.
*   **Deltoid ligament:** Supports the medial aspect of the ankle and the arch.
*   **Plantar aponeurosis:** The thick central and medial bands of the plantar aponeurosis act as a strong structural tie from the calcaneus to the phalanges.

#### 3. Tie Beams (Bowstrings)
These are short intrinsic muscles of the sole that span the longitudinal arch from end to end, pulling the pillars together like the string of a bow.
*   *Abductor hallucis*
*   *Flexor hallucis brevis*
*   *Dorsal interossei*

#### 4. Slings (Suspension)
Long tendons descending from the leg loop under the bones of the foot, acting as slings to pull the arch upward.
*   **[[Tibialis anterior]]:** Inserts into the medial cuneiform and first metatarsal base, pulling the arch upward from the medial side.
*   **Tibialis posterior:** Its extensive insertions across the tarsal bones pull the bones together and support the arch from below.
*   **Flexor hallucis longus & Flexor digitorum longus:** Run longitudinally under the arch, providing dynamic support during the toe-off phase of walking.
*   **Peroneus longus:** Its tendon crosses the sole from lateral to medial, forming a supportive sling under the arch.

### Comparison of Longitudinal Arches

| Feature | Medial Longitudinal Arch | Lateral Longitudinal Arch |
| :--- | :--- | :--- |
| **Height** | High and prominent | Low (rests on the ground) |
| **Mobility** | Highly mobile and resilient | Rigid |
| **Primary Function** | Shock absorption, propulsion (spring) | Weight-bearing and support |
| **Keystone** | Talus | Cuboid |
| **Bones** | Calcaneus, talus, navicular, 3 cuneiforms, 1st-3rd metatarsals | Calcaneus, cuboid, 4th and 5th metatarsals |

### Functions of the Arches
*   **Shock Absorption:** Acts as an elastic spring to absorb the impact of body weight during walking, running, and jumping.
*   **Weight Distribution:** Transmits the weight of the body evenly to the weight-bearing points (calcaneus and metatarsal heads).
*   **Protection:** Creates a concavity in the sole that protects the delicate plantar vessels and nerves from being crushed against the ground.

### Clinical Anatomy
*   **Pes planus (Flat Foot):** This occurs when the medial longitudinal arch collapses, causing the medial border of the foot to touch the ground. If a person with flat feet steps on a wet surface, the footprint shows the impression of the entire sole. It leads to a clumsy gait, loss of the foot's spring action, and inability to run fast.
*   **Pes Cavus (Claw Foot):** An abnormal exaggeration of the medial longitudinal arch, often associated with neurological conditions, leading to hyper-extended metatarsophalangeal joints and flexed interphalangeal joints.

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
