---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 859
---

# Cutaneous Branch of Obturator Nerve

The [[obturator nerve]] is primarily a motor nerve to the medial compartment of the thigh, but it also carries important sensory fibers. Its cutaneous branch is highly variable in its extent and is a key contributor to the sensory innervation of the medial lower limb.

#### Origin and Formation
*   **Root Value:** Ventral divisions of the anterior primary rami of spinal nerves L2, L3, and L4.
*   **Parent Branch:** The cutaneous fibers are carried via the anterior division of the obturator nerve.

#### Course and Relations
The course of the cutaneous branch is intimately related to the muscular anatomy of the medial thigh and its anastomoses with adjacent nerves:
1.  **Descent:** The anterior division of the obturator nerve descends in front of the adductor brevis and behind the pectineus and [[adductor longus]] muscles. 
2.  **Plexus Formation:** At the lower border of the adductor longus, it communicates with the medial cutaneous nerve of the thigh and the saphenous nerve (both branches of the [[femoral nerve]]). 
3.  **Subsartorial Plexus:** This communication forms the subsartorial plexus, which is situated deep to the fascia lata. 

#### Anatomical Variations
The extent of the cutaneous branch is highly variable among individuals:
*   **Typical Pattern:** It usually ends in the subsartorial plexus, giving rise to a few cutaneous filaments that supply a small, variable patch of skin on the proximal medial thigh.
*   **Extended Pattern:** Occasionally, the communicating branch is large and continues as a distinct cutaneous nerve extending to the leg. When this occurs, the nerve emerges from behind the distal border of the adductor longus, descends along the posterior margin of the sartorius muscle to the knee, pierces the deep fascia, and connects with the saphenous nerve. In this variation, the posterior branch of the medial cutaneous nerve is reciprocally small.

> [!warning] Diagram Alert
> course and distribution of the cutaneous branch of the obturator nerve and the subsartorial plexus in the medial thigh

#### Area of Distribution
*   **Primary territory:** Skin of the medial side of the thigh (proximal and variable patch).
*   **Extended territory:** When prolonged, it supplies the skin halfway down the medial side of the leg.

#### Clinical Anatomy
*   **Referred Pain:** The obturator nerve provides articular branches to both the hip and knee joints. Because it also provides cutaneous innervation to the medial thigh and knee region, diseases of the hip joint (such as osteoarthritis or inflammation) frequently present as *referred pain* in the medial thigh or the medial aspect of the knee. 
*   **Diagnostic Value:** During clinical assessment, sensory loss or tingling specifically over the medial aspect of the mid-to-lower thigh can be a subtle indicator of obturator nerve entrapment or pelvic mass compression, distinguishing it from femoral nerve lesions which have a much broader anterior and medial sensory distribution.

### Summary of Medial Thigh Cutaneous Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Anterior division of Obturator Nerve (L2, L3, L4) |
| **Plexus Involved** | Subsartorial nerve plexus |
| **Nerve Communications** | Medial cutaneous nerve of the thigh & Saphenous nerve |
| **Sensory Territory** | Medial aspect of the thigh; occasionally extends to the medial leg |

**Mnemonic to remember the nerves forming the Subsartorial Plexus:**
*“**MOS**t Medial Thighs”*
*   **M** - **M**edial cutaneous nerve of the thigh
*   **O** - **O**bturator nerve (anterior division cutaneous branch)
*   **S** - **S**aphenous nerve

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
