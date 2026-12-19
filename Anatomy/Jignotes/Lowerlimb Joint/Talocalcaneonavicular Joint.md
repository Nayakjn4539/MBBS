---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 929
---

# Talocalcaneonavicular Joint

### Classification and Type of Joint
The Talocalcaneonavicular joint is a compound, multiaxial articulation that exhibits features of a ball-and-socket joint. Functionally and clinically, it is often grouped with the calcaneocuboid joint to form the transverse tarsal (Chopart) joint. 

### Articular Surfaces
The joint represents a complex structural articulation where a rounded "ball" fits into a multi-component "socket".

*   **The "Ball" (Male Surface):** Formed by the ovoid head of the talus, which is continuous with the triple-faceted anterior area of its inferior surface.
*   **The "Socket" (Female Surface):** A continuous concavity formed collectively by three distinct structures:
    1.  The posterior articular surface of the navicular bone.
    2.  The anterior and middle talar facets of the [[calcaneus]].
    3.  The superior, fibrocartilaginous surface of the plantar calcaneonavicular ligament (spring ligament).

> [!warning] Diagram Alert
> diagram showing an exploded or open view of the talocalcaneonavicular joint highlighting the head of the talus and its corresponding socket formed by the navicular, calcaneus, and spring ligament

**Mnemonic for the Socket Components:**
To remember the structures forming the socket for the head of the talus, remember **"Never Call Spring Bad"**:
*   **N**avicular bone
*   **C**alcaneus
*   **S**pring ligament
*   **B**ifurcate ligament (medial limb)

### Ligaments and Joint Capsule
The bones are connected by a fibrous capsule that completely surrounds the articulation. The capsule is relatively thin but is reinforced by several robust ligaments that maintain the integrity of the foot.

| Ligament | Attachments and Anatomical Features |
| :--- | :--- |
| **Plantar Calcaneonavicular (Spring) Ligament** | A broad, thick band connecting the anterior margin of the sustentaculum tali of the calcaneus to the plantar surface of the navicular. It forms the floor of the articular cavity, directly supports the head of the talus, and is the primary maintainer of the [[medial longitudinal arch]]. |
| **Bifurcate Ligament** | A Y-shaped band; its medial limb (calcaneonavicular part) attaches to the lateral aspect of the joint and provides lateral support. |
| **Dorsal Talonavicular Ligament** | Reinforces the capsule dorsally, connecting the neck of the talus to the dorsal surface of the navicular. |
| **Interosseous Talocalcanean Ligament** | Situated in the tarsal sinus, it supports the joint capsule posteriorly. |

### Synovial Membrane and Innervation
*   **Synovial Membrane:** Lines the fibrous capsule. The joint cavity occasionally communicates with the posterior talocalcanean (subtalar) joint cavity.
*   **Nerve Supply:** The joint is innervated by articular branches from the **deep fibular nerve** and the **medial plantar nerve**.

### Important Anatomical Relations
The joint sits in a highly trafficked area of the foot, intimately related to several major neurovascular and musculotendinous structures.

*   **Medial Relations:** From dorsal to plantar, the tendons of the *tibialis posterior* and *flexor digitorum longus* lie superior to the sustentaculum tali. The *flexor hallucis longus* tendon runs deep to the medial and lateral plantar branches of the posterior tibial artery and the tibial nerve. These structures are at risk during medial surgical approaches.
*   **Dorsal Relations:** Moving from medial to lateral, the tendons of the *tibialis anterior* and *extensor hallucis longus*, the deep fibular nerve, the dorsalis pedis artery, and the muscle belly of the *extensor hallucis brevis* pass medially and deep to the tendons of the *extensor digitorum longus* and *fibularis tertius*.

### Movements
The primary movements permitted at the talocalcaneonavicular joint are **inversion** and **eversion** of the foot. These movements do not occur in isolation but act in concert with the subtalar and calcaneocuboid joints to adapt the foot to uneven ground during locomotion.

### Stability and Applied Anatomy
*   **Joint Stability:** The stability of the talocalcaneonavicular joint relies heavily on the bony contours of the socket, the exceptionally strong spring ligament, and the calcaneonavicular component of the bifurcate ligament.
*   **Pes Planus (Flat Foot):** If the spring ligament is chronically overstretched, torn, or weakened, the head of the talus loses its inferior support and is pushed downwards and medially. This results in the collapse of the medial longitudinal arch, leading to acquired flat foot deformity (pes planus).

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
