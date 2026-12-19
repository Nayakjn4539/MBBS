---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 882
---

# Vastus Medialis

The **vastus medialis** is a large, powerful muscle situated in the anterior compartment of the thigh and constitutes one of the four individual heads of the [[Quadriceps femoris]] muscle group. It forms a distinct and palpable fleshy prominence above the medial condyle of the femur, which becomes particularly prominent when the knee is fully extended. 

#### Origin
The muscle has an extensive linear origin wrapping around the shaft of the femur. It arises from:
*   The lower part of the intertrochanteric line.
*   The spiral line of the femur.
*   The medial lip of the linea aspera.
*   The upper one-fourth (proximal part) of the medial supracondylar line.
*   The fascial attachments including the tendons of the adductor longus and adductor magnus, and the medial intermuscular septum.

#### Insertion
The muscle fibers pass downwards and forwards, converging at an average angle of 15° to the long axis of the femur, to attach via a strong aponeurosis:
*   **Patella:** Inserts into the medial one-third of the base and the upper two-thirds of the medial border of the patella.
*   **Knee Capsule:** Gives off a tendinous expansion that significantly reinforces the capsule of the knee joint.
*   **Tibia:** Extends further distally to attach to the medial condyle of the tibia via the medial patellar retinaculum.
*   *Vastus Medialis Obliquus (VMO):* The lowest fibers of the muscle run almost horizontally and form a bulge medial to the upper half of the patella. This specific horizontal portion is functionally distinguished by some authors as the vastus medialis obliquus. 

#### Nerve Supply
*   It is innervated by the [[Femoral nerve]] (originating from the dorsal divisions of the ventral rami of spinal segments L2, L3, and L4). 
*   The specific branch supplying the vastus medialis also continues distally to provide articular sensory branches to the knee joint.

#### Actions and Functions
*   **Knee Extension:** Works synergistically with the other quadriceps muscles to powerfully extend the leg at the knee joint.
*   **Terminal Locking:** It plays a specific role in medially rotating the femur on the tibia during the terminal "locking" stage of knee extension, maintaining upright posture.
*   **Patellar Stabilization:** The vastus medialis exerts a critical medial pull on the patella, preventing its lateral displacement during contraction of the quadriceps mechanism.

#### Topographical Relations
*   **Superficial:** It is partly covered by the rectus femoris and the sartorius muscles.
*   **Deep:** Forms the lateral wall of the [[adductor canal]] (Hunter’s canal) in the middle third of the thigh, sheltering the femoral vessels and saphenous nerve. 

#### Clinical Anatomy
*   **Patellar Dislocation and Tracking:** Because of the natural outward angulation between the long axes of the thigh and leg, the patella has a tendency to dislocate laterally. The insertion of the vastus medialis extends to a lower level on the patella than that of the vastus lateralis, actively counteracting this lateral pull and keeping the patella centered in the trochlear groove.
*   **Muscle Atrophy:** In traumatic injuries or degenerative diseases of the knee joint (like osteoarthritis), the vastus medialis is characteristically the *first muscle to atrophy* and the *last to recover* its strength.
*   **Clinical Testing:** The integrity of the vastus medialis is tested by asking the patient to lie supine with the knee partially flexed. The physician then asks the patient to straighten the knee against downward resistance applied to the leg, whilst palpating the contracting muscle belly just above the medial knee.

| Feature | Anatomical Description |
| :--- | :--- |
| **Compartment** | Anterior (extensor) compartment of the thigh |
| **Origin** | Intertrochanteric line, spiral line, medial lip of linea aspera, medial supracondylar line |
| **Insertion** | Medial border of patella and medial condyle of tibia (via retinaculum) |
| **Nerve Supply**| Femoral nerve (L2, L3, L4) |
| **Main Actions** | Extends knee joint; dynamically stabilizes patella to prevent lateral dislocation |

> [!warning] Diagram Alert
> Anterior view of the femur and patella highlighting the extensive origin of the vastus medialis along the linea aspera and its insertion into the medial border of the patella

**Mnemonic:**
To remember the primary stabilizing function of this muscle on the kneecap:
*"**V**astus **M**edialis makes the patella **V**ery **M**edial."* (It prevents the kneecap from shifting laterally).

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
