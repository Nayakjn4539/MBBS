---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 778
---

# Popliteal Lymph Node

### Location and Anatomical Relations
The popliteal lymph nodes are a small group of nodes situated within the [[popliteal fossa]] at the back of the knee. 
*   **Depth:** They are located deep to the deep fascia (popliteal fascia) of the lower limb.
*   **Vascular Relations:** The nodes are clustered near the termination of the small saphenous vein where it pierces the deep fascia to join the popliteal vein. 
*   **Specific Node Position:** One prominent node is characteristically positioned directly between the popliteal artery and the oblique popliteal ligament.

> [!warning] Diagram Alert
> anatomical location and drainage pathways of the popliteal lymph nodes in the lower limb

### Lymphatic Drainage

The popliteal lymph nodes act as an important regional filtration station for specific superficial and deep areas of the distal lower limb.

| Pathway | Anatomical Structures / Territories Involved |
| :--- | :--- |
| **Afferents (Incoming Lymph)** | **1.** The superficial territory drained by the small (short) saphenous vein, which includes the lateral side of the foot, sole, and posterolateral leg.<br>**2.** The deep parts of the leg, utilizing lymphatic vessels that ascend alongside the anterior and posterior tibial blood vessels.<br>**3.** The structures of the [[knee joint]]. |
| **Efferents (Outgoing Lymph)** | The efferent lymphatic vessels ascend from the popliteal fossa, running alongside the popliteal and femoral vessels. They ultimately terminate by draining into the deep inguinal lymph nodes located in the groin. |

> **Mnemonic:** 
> To easily remember the structures that drain into the popliteal lymph nodes, think of the word **SKD** (Skid):
> *   **S** - **S**mall saphenous vein territory (lateral foot/leg)
> *   **K** - **K**nee joint
> *   **D** - **D**eep parts of the leg

### Clinical Anatomy

*   **Pathological Enlargement:** The popliteal lymph nodes commonly become enlarged and tender secondary to infections, inflammatory processes, or malignancies affecting the lateral side of the foot or sole. 
*   **Clinical Palpation:** In a healthy individual, these deep nodes are typically not palpable. When enlarged, they can be clinically examined by palpating deep along the line of the popliteal vessels. The optimal technique requires the patient's knee to be passively supported and gradually moved from a position of full extension into semi-flexion to relax the surrounding popliteal fascia and hamstring tendons.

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
