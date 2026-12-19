---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 893
---

# Superior Gemellus

### Superior Gemellus Muscle

The **Superior Gemellus** (or *Gemellus superior*) is a small, narrow, accessory muscle located deep within the gluteal region. It acts synergistically with the [[obturator internus]] and the *gemellus inferior* to form a tricipital (three-headed) functional unit that stabilizes and rotates the hip joint.

#### Anatomical Attachments
The superior gemellus lies horizontally in the posterior pelvis, bridging the gap between the pelvic bone and the proximal femur.

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the external surface of the ischial spine. |
| **Insertion** | Blends along the length of the superior surface of the *obturator internus tendon* and inserts into the medial side of the greater trochanter of the femur. |

#### Nerve Supply and Root Value
*   **Innervation:** Supplied by the **nerve to obturator internus**.
*   **Root Value:** **L5, S1** (Ventrolateral branches of the sacral plexus). 

#### Actions and Functions
As a member of the short lateral rotators of the hip, the superior gemellus is crucial for dynamic stabilization and precise movements of the lower limb. 
*   **Lateral Rotation:** It *laterally (externally) rotates* the extended femur at the hip joint.
*   **Abduction:** It assists in the *abduction* of the flexed femur at the hip joint.
*   **Stabilization:** Steadies the head of the femur in the acetabulum during locomotion.

#### Important Topographical Relations
*   **Superiorly:** It lies immediately inferior to the *piriformis* muscle.
*   **Inferiorly:** It rests directly superior to the *obturator internus tendon*.
*   **Superficially (Posteriorly):** It is completely covered by the massive *gluteus maximus* muscle.
*   **Deep (Anteriorly):** It lies posterior to the hip joint capsule.

> [!warning] Diagram Alert
> Posterior view of the deep gluteal region showing the short lateral rotators of the hip including the superior gemellus, obturator internus, and inferior gemellus inserting into the greater trochanter

#### Mnemonic for Deep Lateral Rotators of the Hip
To remember the top-to-bottom anatomical order of the deep lateral rotators of the thigh (including the Superior Gemellus), use the following mnemonic:
**P**iece **G**oods **O**ften **G**o **O**n **Q**uilts
*   **P**iriformis
*   **G**emellus superior
*   **O**bturator internus
*   **G**emellus inferior
*   **O**bturator externus
*   **Q**uadratus femoris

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
