---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 864
---

# Posterior Cutaneous Nerve of Thigh

**Root Value and Origin**
*   **Origin:** It is a direct branch of the [[Sacral plexus]].
*   **Root Value:** S1, S2, S3. 
*   **Ventral and Dorsal Divisions:** Formed by the dorsal divisions of the ventral primary rami of S1 and S2, and the ventral divisions of the ventral primary rami of S2 and S3.

**Course and Relations**
The nerve follows a distinct vertical path from the pelvis down to the upper leg, remaining strictly sensory throughout its course. 

*   **In the Pelvis and Gluteal Region:**
    *   The nerve arises in the pelvis and exits through the Greater sciatic foramen.
    *   It emerges into the gluteal region strictly **below** the Piriformis muscle.
    *   It runs downwards, lying medial to or directly posterior (superficial) to the sciatic nerve.
*   **In the Back of the Thigh:**
    *   It descends straight down the back of the thigh, lying immediately deep to the deep fascia (fascia lata).
*   **In the Popliteal Region and Leg:**
    *   It forms a content of the upper half of the [[Popliteal fossa]].
    *   Around the middle of the popliteal fossa, it pierces the deep fascia to become superficial.
    *   It accompanies the small saphenous vein and runs downwards to supply the skin over the upper half of the back of the leg.

> [!warning] Diagram Alert
> pathway of the posterior cutaneous nerve of thigh from the sacral plexus through the greater sciatic foramen down to the popliteal fossa and calf

**Branches and Distribution**
As a purely sensory nerve, it provides cutaneous innervation to several distinct regions along the posterior aspect of the lower limb and pelvic area.

| Branch Type | Area of Cutaneous Distribution |
| :--- | :--- |
| **Gluteal Branches** | Curve upwards over the lower border of the gluteus maximus to supply the skin of the lower part of the gluteal region (buttock). |
| **Perineal Branch** | Passes medially to supply the skin of the perineum and the posterior aspect of the scrotum (or labium majus in females). |
| **Femoral Branches** | Multiple branches that pierce the deep fascia to supply the skin over the entire back of the thigh. |
| **Sural (Leg) Branches** | The terminal continuation of the nerve that supplies the skin over the upper half of the posterior leg (calf). |

**Clinical Anatomy**
*   **Gluteal Intramuscular Injections:** Because the posterior cutaneous nerve of the thigh enters the gluteal region below the piriformis muscle (in the lower medial quadrant) closely associated with the sciatic nerve, it is at high risk of iatrogenic injury from improperly placed gluteal injections. To avoid this, intramuscular injections must *always* be administered in the upper outer quadrant of the buttock.
*   **Perineal Pain Syndromes:** Entrapment or trauma to the perineal branch of the posterior cutaneous nerve of the thigh can lead to chronic, localized perineal pain, which is an important differential diagnosis in idiopathic pelvic floor or perineal pain.
*   **Sensory Deficits:** A lesion to this nerve (or its roots) results in a defined pattern of sensory loss (anesthesia) over the lower buttock, the posterior aspect of the thigh, the perineum, and the upper calf. Motor function of the lower limb remains entirely intact, as this nerve carries no motor fibers.

**Mnemonic**
To remember the root value and territory:
*   ***S1, S2, S3*** *keeps the posterior thigh pain-free!*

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
