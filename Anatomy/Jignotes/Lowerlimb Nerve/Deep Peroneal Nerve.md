---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 872
---

# Deep Peroneal Nerve

### Deep Peroneal Nerve (Deep Fibular Nerve)

**Origin and Root Value**
*   **Root Value:** L4, L5, S1, S2 (derived from the dorsal divisions of the ventral primary rami).
*   **Origin:** It is one of the two terminal branches of the [[common peroneal nerve]] (the other being the superficial peroneal nerve). It arises on the lateral side of the neck of the fibula, under cover of the upper fibers of the peroneus longus muscle.

**Course and Relations**
1.  **Beginning:** The nerve originates lateral to the neck of the fibula.
2.  **Entry into Anterior Compartment:** It enters the anterior compartment of the leg by piercing the anterior intermuscular septum. 
3.  **Descent in the Leg:** It then pierces the extensor digitorum longus muscle and comes to lie next to the [[anterior tibial artery]]. It descends along the interosseous membrane. 
4.  **Relation to the Anterior Tibial Artery:** The nerve has a very specific crossing relationship with the artery as it descends:
    *   *Upper one-third of leg:* Lateral to the artery.
    *   *Middle one-third of leg:* Anterior to the artery.
    *   *Lower one-third of leg:* Lateral to the artery.
5.  **Ankle and Foot:** It passes deep to the superior and inferior extensor retinacula. 
6.  **Termination:** The nerve ends on the dorsum of the foot, close to the ankle joint, by dividing into its lateral and medial terminal branches.

> [!warning] Diagram Alert
> Course, relations, and branches of the deep peroneal nerve from the neck of the fibula to the dorsum of the foot

**Branches and Distribution**

The deep peroneal nerve is the primary nerve of the anterior compartment of the leg and the dorsum of the foot.

**1. Muscular Branches (in the Leg)**
It supplies all four muscles of the anterior compartment of the leg:
*   Tibialis anterior
*   Extensor hallucis longus
*   Extensor digitorum longus
*   Peroneus tertius

**2. Terminal Branches (on the Dorsum of the Foot)**
*   **Lateral Terminal Branch:** Turns laterally and passes deep to the [[extensor digitorum brevis]]. It ends in an enlargement called a *pseudoganglion*. From this pseudoganglion, muscular branches arise to supply the extensor digitorum brevis, and articular branches supply the adjacent tarsal joints.
*   **Medial Terminal Branch:** Continues distally alongside the dorsalis pedis artery. It supplies the skin adjoining the **first interdigital cleft** (the web space between the big toe and the second toe) and gives articular branches to the proximal joints of the big toe.

**3. Articular Branches**
Supplies the ankle joint, tarsal joints, tarsometatarsal joints, and the metatarsophalangeal joint of the big toe.

### Muscles Supplied by the Deep Peroneal Nerve

| Muscle | Location | Primary Action |
| :--- | :--- | :--- |
| **Tibialis anterior** | Anterior leg | Dorsiflexion and inversion of the foot |
| **Extensor hallucis longus** | Anterior leg | Extension of the big toe and dorsiflexion |
| **Extensor digitorum longus** | Anterior leg | Extension of lateral four toes and dorsiflexion |
| **Peroneus tertius** | Anterior leg | Dorsiflexion and eversion of the foot |
| **Extensor digitorum brevis** | Dorsum of foot | Extension of the toes (supplied via lateral terminal branch) |

> **Mnemonic for the muscles supplied by the Deep Peroneal Nerve:**
> **T**om **H**as **D**irty **P**ants
> **T**ibialis anterior, extensor **H**allucis longus, extensor **D**igitorum longus, **P**eroneus tertius.

> **Mnemonic for its relation to the Anterior Tibial Artery descending down the leg:**
> **LAL**
> **L**ateral (upper third), **A**nterior (middle third), **L**ateral (lower third).

### Clinical Anatomy & Applied Significance

*   **Injury and foot drop:** Paralysis of the muscles of the anterior compartment of the leg due to deep peroneal nerve injury results in the loss of dorsiflexion of the foot. This causes the foot to fall into a plantarflexed position, a condition clinically known as foot drop. The patient will present with a high-stepping gait to prevent the toes from dragging on the ground.
*   **Sensory Loss:** If the deep peroneal nerve is injured completely, sensory loss is remarkably small and strictly confined to the skin of the **first interdigital cleft** (web space between the 1st and 2nd toes). 
*   **Clinical Monitoring (Cast Application):** Sensation in the first web space is frequently used by clinicians to monitor the status of the deep fibular (peroneal) nerve when motor function cannot be easily assessed, such as when a patient's leg and foot are encased in a plaster cast. 
*   **Anterior Compartment Syndrome:** Because the anterior compartment is tightly bound by bone and deep fascia, swelling or hemorrhage in this compartment can compress the deep peroneal nerve, leading to ischemia, severe pain, muscle necrosis, and nerve palsy.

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
