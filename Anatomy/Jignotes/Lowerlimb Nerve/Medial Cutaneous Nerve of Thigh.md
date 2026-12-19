---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 857
---

# Medial Cutaneous Nerve of Thigh

**Origin and Root Value**
*   **Source:** It is a direct branch of the anterior division of the [[femoral nerve]].
*   **Root Value:** Ventral rami of **L2 and L3** spinal nerves. 

**Course and Relations**
*   **Beginning:** The nerve arises within the [[femoral triangle]] in the upper part of the thigh.
*   **Descent:** It courses downwards and medially, crossing anterior to the femoral vessels.
*   **Division:** Within the thigh, it divides into two distinct branches: the **anterior division** and the **posterior division**.

**Subsartorial Plexus**
*   **Formation:** The medial cutaneous nerve of the thigh plays a major role in forming the subsartorial plexus.
*   **Location:** This plexus is situated deep to the fascia lata, specifically at the lower border of the adductor longus muscle.
*   **Contributing Nerves:** It is formed by the communication between:
    1.  Medial cutaneous nerve of the thigh
    2.  Branches of the [[saphenous nerve]]
    3.  Branches of the [[obturator nerve]].

*Mnemonic to remember the nerves of the Subsartorial Plexus:* 
**S.O.M.e** nerves make the plexus:
**S** - **S**aphenous nerve
**O** - **O**bturator nerve
**M** - **M**edial cutaneous nerve of thigh

> [!warning] Diagram Alert
> Course and distribution areas of the medial cutaneous nerve of the thigh

**Branches and Cutaneous Distribution**
The nerve primarily provides sensory (cutaneous) innervation to the medial aspect of the lower limb. 

| Branch/Division | Area of Sensory Distribution |
| :--- | :--- |
| **Main Trunk / General Supply** | Skin on the medial side of the lower two-thirds of the thigh. |
| **Anterior Division** | Descends to supply the skin over the anteromedial aspect of the thigh. |
| **Posterior Division** | Descends along the posterior margin of the sartorius muscle to the knee; it supplies the skin of the uppermost part of the medial area of the calf (leg). |

**Clinical and Applied Anatomy**
*   **Sensory Deficit in Nerve Lesions:** If the main trunk of the femoral nerve is injured (e.g., by wounds in the groin or pelvic fractures), the medial cutaneous nerve of the thigh will be compromised. This results in a sensory deficit (anesthesia or hypoaesthesia) on the anterior and medial sides of the thigh, extending down to the medial side of the upper calf. 
*   **Surgical Landmarks:** Its close relationship to the great saphenous vein means that care must be taken during venous cutdown, venesection, or saphenous vein harvesting (often used for coronary bypass) to avoid iatrogenic injury to the medial cutaneous nerve branches or the adjacent saphenous nerve.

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
