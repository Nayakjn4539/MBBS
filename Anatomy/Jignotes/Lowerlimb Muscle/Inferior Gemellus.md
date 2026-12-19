---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 894
---

# Inferior Gemellus

### Inferior Gemellus Muscle

**Overview**
The **inferior gemellus** (or gemellus inferior) is a small, deep muscle of the gluteal region. It acts primarily as one of the short lateral rotators of the lower limb. Functionally and anatomically, it is intimately associated with the obturator internus tendon, bridging the gap between the pelvic bone and the proximal femur. 

**Attachments**
| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the upper part of the ischial tuberosity. |
| **Insertion** | Inserts into the medial surface of the greater trochanter of the femur, blending along with the tendon of the obturator internus. |

> [!warning] Diagram Alert
> posterior view of the deep gluteal region showing the origins and insertions of the short lateral rotators including the inferior gemellus and its relation to the obturator internus tendon

**Nerve Supply**
*   **Innervation:** Supplied by the [[Nerve to quadratus femoris]].
*   **Root Value:** Ventral rami of L4, L5, S1 (with some fibers tracing to L5, S1, S2).
*   *Note:* In its course, this nerve supplies both the inferior gemellus and the quadratus femoris muscle, and it also provides an articular branch to the [[hip joint]].

**Actions**
*   **Lateral Rotation:** It powerfully *laterally rotates* the extended femur at the hip joint.
*   **Abduction:** It *abducts* the flexed femur at the hip joint.
*   **Stabilization:** Along with the other short rotators, it acts as a dynamic stabilizer to steady the head of the femur securely within the acetabulum during movement.

**Anatomical Relations**
*   **Superiorly:** It lies immediately inferior to the tendon of the obturator internus, whose tendon courses between the superior and inferior gemelli.
*   **Inferiorly:** It rests just superior to the quadratus femoris muscle.
*   **Posteriorly:** It is completely covered by the large, bulky gluteus maximus muscle, positioning it deep within the buttock.

**Mnemonic for Deep Lateral Rotators of the Hip**
To remember the correct superior-to-inferior anatomical order of the deep lateral rotators of the hip, use the mnemonic:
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
