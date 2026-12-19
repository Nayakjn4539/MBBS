---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 886
---

# Adductor Brevis

The adductor brevis is a triangular-shaped intrinsic muscle located in the medial compartment of the thigh. It lies deeper than the pectineus and adductor longus, and anterior to the adductor magnus. 

> [!warning] Diagram Alert
> anatomical position and attachments of the adductor brevis muscle in the medial compartment of the thigh

#### Origin and Insertion

*   **Origin:** It arises via a narrow attachment from the anterior/external surface of the body of the pubis and the outer surface of the inferior pubic ramus. This origin is situated between the attachments of the gracilis and the obturator externus.
*   **Insertion:** The muscle fibres expand as they pass posterolaterally to insert via an aponeurosis onto the posterior surface of the proximal [[femur]]. The insertion forms a line extending from the lesser trochanter down to the upper third of the linea aspera. This insertion lies immediately behind the pectineus and the upper part of the adductor longus.

#### Nerve and Blood Supply

*   **Nerve Supply:** The muscle is innervated by the [[Obturator nerve]] (roots L2, L3). Because the nerve splits around the muscle, the adductor brevis can be supplied by either the *anterior* or the *posterior* division of the obturator nerve.
*   **Blood Supply:** It receives its blood supply primarily from the [[profunda femoris artery]] and the obturator artery. The medial circumflex femoral artery is also closely related to its upper border. 

#### Actions

*   **Primary Action:** It is a powerful adductor of the thigh at the hip joint. 
*   **Secondary Action:** It assists in the flexion of the thigh. Along with other adductor muscles, it acts as a posture controller during standing and walking.

#### Anatomical Relations

The adductor brevis serves as a critical anatomical landmark for the neurovascular structures of the medial thigh, specifically separating the divisions of the obturator nerve.

*   **Anterior Relations:** The pectineus, adductor longus, the anterior division of the obturator nerve, and the profunda femoris artery lie anterior to it. 
*   **Posterior Relations:** The adductor magnus and the posterior division of the obturator nerve are located posterior to the muscle. 
*   **Superior Relations:** The upper border is related to the medial circumflex femoral artery, the obturator externus muscle, and the conjoined tendon of the psoas major and iliacus.
*   **Inferior Relations:** The lower border is related to the gracilis and the adductor magnus.
*   **Piercing Structures:** Near its femoral attachment, the adductor brevis is pierced by the second perforating artery, or sometimes both the first and second perforating branches of the profunda femoris artery.

#### Summary Table of Adductor Brevis

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | External surface of the body and inferior ramus of the pubis |
| **Insertion** | Line extending from the lesser trochanter to the upper third of the linea aspera |
| **Nerve Supply** | Obturator nerve (L2, L3) - either anterior or posterior division |
| **Primary Action** | Adducts the thigh at the hip joint; assists in thigh flexion |

#### Mnemonic
To remember the muscles of the medial (adductor) compartment of the thigh supplied by the obturator nerve, use:
**"A**ll **A**dductors **A**re **G**reat **P**als"
*   **A**dductor longus
*   **A**dductor brevis
*   **A**dductor magnus
*   **G**racilis
*   **P**ectineus *(Hybrid muscle: primarily femoral nerve, but occasionally receives a branch from the anterior division of the obturator nerve)*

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
