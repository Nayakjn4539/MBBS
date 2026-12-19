---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 775
---

# Greater Sciatic Foramina

### Greater Sciatic Foramen

The Greater sciatic foramen is a major anatomical passageway connecting the pelvis to the gluteal region of the lower limb. It serves as the primary "gateway" through which major neurovascular structures exit the pelvic cavity to supply the lower extremity and perineum. 

#### Formation and Boundaries
The foramen is formed by the anatomical conversion of the greater sciatic notch of the hip bone into a closed loop, facilitated by two major pelvic ligaments.

*   **Anterolaterally:** The greater sciatic notch of the ilium and ischium.
*   **Posteromedially:** The [[Sacrotuberous ligament]] (extends from the posterior iliac spines and sacrum to the ischial tuberosity).
*   **Inferiorly:** The [[Sacrospinous ligament]] (extends from the sacrum/coccyx to the ischial spine) and the ischial spine itself.
*   **Superiorly:** The anterior sacroiliac ligament.

> [!warning] Diagram Alert
> boundaries of the greater sciatic foramen formed by the hip bone and the sacrospinous and sacrotuberous ligaments

#### The Key Muscle: Piriformis
The Piriformis muscle is the pivotal anatomical landmark of this region. It emerges from the anterior surface of the sacrum, passes directly through the greater sciatic foramen, and almost completely fills the space. By doing so, it acts as a central divider, splitting the foramen into two distinct compartments:
1.  **Suprapiriform Foramen** (Above the piriformis)
2.  **Infrapiriform Foramen** (Below the piriformis)

---

### Contents of the Greater Sciatic Foramen

All neurovascular structures traversing this foramen are organized based on their relationship to the piriformis muscle.

| Location | Nerves | Blood Vessels |
| :--- | :--- | :--- |
| **Above the Piriformis** | • Superior gluteal nerve | • Superior gluteal artery <br>• Superior gluteal vein |
| **Below the Piriformis** | • [[Sciatic nerve]] <br>• Inferior gluteal nerve <br>• Posterior cutaneous nerve of the thigh <br>• Nerve to quadratus femoris <br>• Nerve to obturator internus <br>• Pudendal nerve | • Inferior gluteal artery <br>• Inferior gluteal vein <br>• Internal pudendal artery <br>• Internal pudendal vein |

#### Special Pathway: The "Pin" Structures
Three specific structures exit the pelvis through the greater sciatic foramen (below the piriformis), briefly course over the ischial spine/sacrospinous ligament in the gluteal region, and immediately hook back into the perineum via the *lesser sciatic foramen*. These structures are:
1.  **P**udendal nerve
2.  **I**nternal pudendal vessels (artery and vein)
3.  **N**erve to obturator internus

> [!warning] Diagram Alert
> posterior view of the gluteal region showing structures emerging above and below the piriformis muscle and the PIN structures hooking around the ischial spine

---

### Exam-Ready Mnemonic

To easily remember the structures passing **below the piriformis muscle** through the greater sciatic foramen, remember the phrase **"SNIP NIP"**:

*   **S**ciatic nerve (thickest nerve in the body)
*   **N**erve to quadratus femoris
*   **I**nferior gluteal nerve and vessels
*   **P**osterior cutaneous nerve of the thigh
*   **N**erve to obturator internus
*   **I**nternal pudendal vessels
*   **P**udendal nerve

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
