---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 885
---

# Adductor Longus

### Anatomy of the Adductor Longus Muscle

The **adductor longus** is a triangular-shaped, flat skeletal muscle located in the medial (adductor) compartment of the thigh. It is one of the primary muscles responsible for the adduction of the lower limb and plays a significant role as a posture controller. 

#### Origin, Insertion, Innervation, and Action
The primary attachments and functional characteristics of the adductor longus are highly tested in anatomy examinations. 

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises by a narrow, flat tendon from the external surface of the front of the body of the pubis. It is specifically located in a triangular depression inferior to the pubic crest and lateral to the pubic symphysis. |
| **Insertion** | Inserts into the middle one-third of the linea aspera on the posterior surface of the shaft of the femur. Its attachment lies between the vastus medialis and the adductor brevis and magnus. |
| **Nerve Supply** | Anterior division of the [[obturator nerve]] (Root value: L2, L3, L4). |
| **Action** | Powerful adductor of the thigh at the hip joint. It also assists in flexing the thigh and medially rotating the thigh at the hip joint. |

#### Topographical Relations
The relations of the adductor longus are clinically and surgically important due to its proximity to major neurovascular bundles.

| Aspect | Structures Related |
| :--- | :--- |
| **Anterior Surface** | Spermatic cord, great saphenous vein with fascia lata, femoral vessels, and the sartorius muscle. |
| **Posterior Surface** | Adductor brevis, adductor magnus, anterior division of the obturator nerve, and the profunda femoris vessels. |
| **Medial Border** | Gracilis muscle. |
| **Lateral Border** | Pectineus muscle. |

#### Structural and Regional Significance
*   **[[femoral triangle]]:** The medial border of the adductor longus forms the medial boundary of the femoral triangle, and the muscle itself contributes to the medial part of the floor of this triangle. 
*   **[[adductor canal]] (Hunter's Canal):** The adductor longus forms the upper part of the posteromedial wall (or floor) of the adductor canal, while the adductor magnus forms the lower part.
*   **Rider's Bone:** Occasionally, a sesamoid bone known as the "rider's bone" may develop near the origin tendon of the adductor longus muscle at the pubis.

> [!warning] Diagram Alert
> anatomical position and relations of the adductor longus muscle in the medial compartment of the thigh

#### Easy to Remember Mnemonic
To remember the muscles of the medial (adductor) compartment of the thigh in order from superficial/medial to deep/lateral, use the mnemonic:
**"Pigs Always Love Big Muddy Grunts"**
*   **P**ectineus
*   **A**dductor **L**ongus
*   **A**dductor **B**revis
*   **A**dductor **M**agnus
*   **G**racilis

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
