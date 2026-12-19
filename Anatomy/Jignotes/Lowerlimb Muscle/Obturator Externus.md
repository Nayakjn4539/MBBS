---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 889
---

# Obturator Externus

### Anatomical Overview
The Obturator Externus is a flat, triangular muscle located deep within the medial (adductor) compartment of the thigh. Although topographically situated in the medial compartment, it is functionally grouped with the muscles of the gluteal region because it acts as a short lateral rotator of the [[hip joint]].

> [!warning] Diagram Alert
> posterior view of the hip joint and pelvis showing the origin of the obturator externus and its tendon wrapping around the neck of the femur

### Origin and Insertion
*   **Origin:** The muscle arises from the external (outer) surface of the obturator membrane and the adjacent outer surface of the bony margins of the obturator foramen of the pelvis.
*   **Insertion:** The muscle fibers converge to form a tendon that runs upwards and laterally, passing behind the neck of the femur to enter the gluteal region, where it inserts into the trochanteric fossa.

### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated by the **posterior division** of the [[obturator nerve]] (spinal segments L3, L4).
*   **Blood Supply:** The muscle receives a variable pattern of blood supply from the obturator artery and the medial circumflex femoral artery. 

### Actions
*   It acts primarily as a **lateral rotator** of the extended femur at the hip joint.

### Anatomical Relations
The spatial relationships of the Obturator Externus are highly clinically relevant, particularly regarding the neurovascular structures of the medial thigh:
*   **Nerve Relations:** The anterior branch of the obturator nerve enters the thigh by passing *in front* of the obturator externus muscle. The posterior branch of the obturator nerve *pierces* the muscle.
*   **Vascular Relations:** The obturator vessels lie deep to the muscle, sandwiched between the obturator externus and the obturator membrane.
*   **Bursa:** A bursa is frequently interposed between the tendon of the obturator externus and the capsule of the hip joint and femoral neck; this bursa often communicates with the joint cavity of the hip. 

### Summary Table

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Outer surface of the obturator membrane and adjacent bony margins of the obturator foramen |
| **Insertion** | Trochanteric fossa of the femur |
| **Nerve Supply** | Posterior division of the obturator nerve (L3, L4) |
| **Blood Supply** | Obturator artery, medial circumflex femoral artery |
| **Action** | Laterally rotates the extended thigh at the hip joint |

### Mnemonic for Memorization
To remember the nerve supply relation of the Obturator Externus:
**"Anterior Avoids, Posterior Pierces"**
*   The **A**nterior division of the obturator nerve **A**voids the muscle (passes in front).
*   The **P**osterior division of the obturator nerve **P**ierces the muscle.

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
