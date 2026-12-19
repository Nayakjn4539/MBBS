---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 899
---

# Tibialis Anterior

# Tibialis Anterior Muscle

### Muscle Summary Table
| Feature | Description |
| :--- | :--- |
| **Origin** | Lateral condyle and upper 2/3rd of the lateral surface of the tibial shaft, interosseous membrane. |
| **Insertion** | Inferomedial surface of the medial cuneiform and base of the 1st metatarsal bone. |
| **Nerve Supply** | [[Deep peroneal nerve]] (L4, L5). |
| **Arterial Supply** | Anterior tibial artery. |
| **Primary Actions** | Dorsiflexion of the foot, inversion of the foot, and dynamic support of the [[medial longitudinal arch]]. |

### Origin
The tibialis anterior is a spindle-shaped, multipennate muscle situated in the anterior compartment of the leg. It has an extensive origin from:
*   The **lateral condyle** of the tibia.
*   The **proximal one-half to two-thirds** of the lateral surface of the shaft of the tibia.
*   The adjoining anterior surface of the interosseous membrane.
*   The deep surface of the deep fascia of the leg.
*   The intermuscular septum separating it from the extensor digitorum longus muscle.

### Insertion
The muscle fibers converge to form a tendon in the lower third of the leg. 
*   The tendon descends vertically and passes through the medial compartments of the **superior and inferior extensor retinacula**.
*   It inclines medially to insert into the **inferomedial surface of the medial cuneiform** bone and the adjoining part of the **base of the first metatarsal bone**.

### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated by the **deep peroneal nerve** (also known as the deep fibular nerve), carrying fibers from spinal segments **L4 and L5**.
*   **Blood Supply:** The main belly of the muscle is supplied by the **anterior tibial artery** (via medial and anterior branches). Its tendon is supplied by networks from the anterior medial malleolar artery, dorsalis pedis artery, and medial tarsal arteries.

### Actions and Functional Importance
*   **Dorsiflexion:** It is a powerful dorsiflexor of the foot at the ankle joint.
*   **Inversion:** It acts as an invertor of the foot at the subtalar and transverse tarsal joints.
*   **Postural Support:** It acts dynamically to support the medial longitudinal arch of the foot. 
*   **Gait Stabilization:** During walking, it helps to keep the leg vertical, especially when navigating uneven ground.

### Important Anatomical Relations
*   **Superficial:** The muscle belly is superficial and readily palpable lateral to the anterior border (shin) of the tibia.
*   **Deep:** It lies directly over the tibia and the interosseous membrane.
*   **Lateral:** The extensor digitorum longus and extensor hallucis longus muscles lie lateral to it.
*   **Neurovascular Bundle:** In the upper part of the leg, the tibialis anterior muscle overlaps the anterior tibial vessels and the deep peroneal nerve.

### Clinical Anatomy
*   **Foot Drop:** Because the tibialis anterior is the primary dorsiflexor of the foot, injury to the common or deep peroneal nerve leads to paralysis of this muscle. This results in **foot drop**, a condition where the patient cannot dorsiflex the foot, causing the foot to drag during the swing phase of walking.
*   **Anterior Tibial Compartment Syndrome (Fresher's Syndrome):** Strenuous or unaccustomed exercise (like excessive running) can lead to swelling and edema of the muscles within the tight fascial confines of the anterior compartment. This causes severe pain over the anterior leg due to ischemic compression of the tibialis anterior and adjacent extensor muscles.
*   **Clinical Testing:** The integrity of the tibialis anterior is tested by asking the patient to dorsiflex and invert the foot against resistance while the physician palpates the contracting muscle belly on the front of the leg.

> [!warning] Diagram Alert
> illustration showing the origin, course, and insertion of the tibialis anterior muscle on the lower limb skeleton

**Mnemonic for structures passing under the extensor retinaculum of the ankle (From medial to lateral):**
**T**all **H**imalayas **A**re **N**ever **D**ry **P**laces
*   **T**ibialis anterior
*   **E**xtensor **H**allucis longus
*   **A**nterior tibial artery
*   **D**eep peroneal **N**erve
*   **E**xtensor **D**igitorum longus
*   **P**eroneus tertius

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
