---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 791
---

# Obturator Foramen

### Definition and Location
*   The **obturator foramen** is a large, prominent gap situated in the Hip bone.
*   It is located anteroinferior to the [[Acetabulum]] and is anatomically framed between the [[Pubis]] and the [[Ischium]].

### Boundaries
The margins of the foramen are formed by the union of two bones of the pelvis:
*   **Anterior and Superior Boundary:** Formed by the body and the superior and inferior rami of the pubis.
*   **Posterior and Inferior Boundary:** Formed by the body and the ramus of the ischium.

### Sex Differences in the Obturator Foramen
The shape of the foramen exhibits distinct sexual dimorphism, which is useful in forensic and anatomical sex determination of a pelvis:

| Feature | Male Pelvis | Female Pelvis |
| :--- | :--- | :--- |
| **Shape & Size** | Large and oval-shaped | Small and triangular-shaped |

### The Obturator Membrane and Canal
*   **Obturator Membrane:** In a living body, the foramen is not an open hole; it is almost completely closed by a strong, fibrous connective tissue sheet known as the *obturator membrane*.
*   **Obturator Canal:** A small, unsealed gap remains at the superior aspect of the obturator membrane. This opening creates a vital passageway connecting the pelvic cavity to the medial compartment of the thigh.
*   **Contents of the Obturator Canal:** The structures traversing this canal can be remembered easily as they all share the same name. 
    1.  [[Obturator nerve]] (enters the thigh from the lumbar plexus)
    2.  **Obturator artery**
    3.  **Obturator vein**

> *Mnemonic to remember the structures passing through the obturator canal:* **NAV** (Obturator **N**erve, **A**rtery, **V**ein).

> [!warning] Diagram Alert
> Anterior and pelvic views of the hip bone showing the shape and boundaries of the obturator foramen along with the obturator membrane and passing neurovascular structures

### Muscle Attachments
The extensive surface area of the obturator membrane and the bony margins of the foramen provide a broad base for the origin of two important lateral rotator muscles of the hip:
1.  **Obturator Externus:** Arises from the *external (superficial) surface* of the obturator membrane and the immediately adjacent pelvic bone. It functions to laterally rotate the thigh at the hip joint.
2.  **Obturator Internus:** Arises from the *deep (pelvic) surface* of the obturator membrane and the surrounding anterolateral wall of the true pelvis. It laterally rotates the extended femur and abducts the flexed femur.

### Clinical Anatomy
*   **Abnormal Obturator Artery (Corona Mortis):** Occasionally, an abnormal or accessory obturator artery may course dangerously close to the femoral ring. This variation is clinically highly significant because the vessel lies in a "dangerous position" and can be inadvertently injured or severed during the surgical repair of a femoral hernia, leading to severe hemorrhage.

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
