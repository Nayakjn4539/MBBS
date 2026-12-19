---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 858
---

# Saphenous Nerve

### Origin and Root Value
*   **Origin:** The saphenous nerve is the largest and longest cutaneous branch of the posterior division of the [[femoral nerve]].
*   **Root Value:** Ventral rami of **L3 and L4** segments of the spinal cord.

### Course and Relations
The saphenous nerve has an extensive course traveling from the thigh down to the foot:
*   **In the Thigh:** It enters the [[adductor canal]] (Hunter's canal), where it initially lies lateral to the femoral artery, then crosses anteriorly to lie medial to it. 
*   **At the Knee:** It leaves the distal end of the adductor canal by emerging through the aponeurotic covering alongside the saphenous branch of the descending genicular artery. It then pierces the deep fascia on the medial side of the knee, emerging between the tendons of the sartorius and gracilis muscles.
*   **In the Leg:** It runs vertically downwards along the medial border of the tibia. It is closely related to the great saphenous vein, lying just in front (anterior) of it.
*   **In the Foot:** Distally, the nerve divides into two branches: one continues down along the tibia to the ankle, while the other passes anterior to the medial malleolus to reach the medial side of the foot.

> [!warning] Diagram Alert
> course and cutaneous distribution of the saphenous nerve in the lower limb

### Branches and Distribution
The saphenous nerve is a purely sensory nerve. Its main branches include:
*   **Branch to Subsartorial Plexus:** Given off near the mid-thigh to contribute to the subsartorial neural plexus.
*   **Infrapatellar Branch:** Arises before the main nerve pierces the deep fascia. It runs downwards and laterally to join the patellar plexus, supplying the skin over the ligamentum patellae.
*   **Terminal Cutaneous Branches:** Supplies the skin over the medial side of the leg and the medial border of the foot, extending distally up to the ball of the big toe (first metatarsophalangeal joint).
*   **Communicating Branches:** Connects with the medial branch of the superficial fibular (peroneal) nerve on the dorsum of the foot.

### Summary of the Saphenous Nerve

| Feature | Description |
| :--- | :--- |
| **Type** | Purely sensory |
| **Origin** | Posterior division of the femoral nerve |
| **Root Value** | L3, L4 |
| **Key Relations** | Crosses anterior to the femoral artery in the adductor canal; runs anterior to the great saphenous vein in the leg |
| **Cutaneous Supply**| Skin of the medial leg and medial border of the foot up to the great toe |

### Clinical Anatomy
*   **Entrapment Neuropathy:** The saphenous nerve may be subjected to entrapment neuropathy as it exits the aponeurotic roof of the adductor canal. This leads to sharp pain, tingling, or numbness in the area of its cutaneous supply on the medial side of the knee and leg.
*   **Iatrogenic Injury during Venesection or Grafting:** Because of its intimate anatomical relationship with the great saphenous vein (running just anterior to it), the saphenous nerve is highly vulnerable to injury during surgical procedures such as venesection (vein cutdown) at the medial malleolus or when harvesting the vein for a coronary artery bypass graft (CABG). Injury results in sensory loss or numbness along the medial side of the leg and foot.

> **Mnemonic:** To remember the key features of the Saphenous nerve, think **SAPH**:
> **S** - **S**ensory nerve only (longest branch of the femoral nerve).
> **A** - **A**nterior to the medial malleolus.
> **P** - **P**atellar plexus contribution (via infrapatellar branch).
> **H** - **H**ugs the great saphenous vein throughout the leg.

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
