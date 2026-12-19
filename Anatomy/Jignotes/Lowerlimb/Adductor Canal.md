---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 773
---

# Adductor Canal

### Adductor Canal (Hunter’s Canal / Subsartorial Canal)

The adductor canal is an aponeurotic, intermuscular tunnel situated on the medial side of the middle one-third of the thigh. It serves as a passageway for structures moving from the anterior thigh to the posterior leg. 

**Extent and Location:**
*   **Superiorly:** Begins at the apex of the [[Femoral triangle]].
*   **Inferiorly:** Ends at the tendinous opening in the adductor magnus muscle (the adductor hiatus).

> [!warning] Diagram Alert
> Cross-section of the middle third of the thigh showing the triangular boundaries of the adductor canal and its neurovascular contents

#### Boundaries of the Adductor Canal
The canal is triangular in cross-section and is bounded by three distinct muscular and fascial walls:

*   **Anterolateral Wall:** Formed by the fleshy belly of the **vastus medialis** muscle.
*   **Posteromedial Wall (Floor):** Formed by the **adductor longus** (in the upper part) and the **adductor magnus** (in the lower part).
*   **Medial Wall (Roof):** Formed by a strong fibrous membrane that bridges the anterolateral and posteromedial walls. This roof is covered and overlapped superficially by the Sartorius muscle.

#### Subsartorial Plexus
A nerve plexus lies directly on the fibrous roof of the adductor canal, under the cover of the sartorius muscle. It supplies the overlying fascia lata and adjacent skin.
*   **Formation of the Plexus:**
    1.  Medial cutaneous nerve of the thigh.
    2.  [[Saphenous nerve]].
    3.  Anterior division of the obturator nerve.

#### Contents of the Adductor Canal
The canal acts as a conduit for major neurovascular structures traversing the lower limb.

| Structure | Description and Course within the Canal |
| :--- | :--- |
| **[[Femoral artery]]** | Enters at the apex of the femoral triangle. It gives off muscular branches and the **descending genicular artery** (which divides into a superficial saphenous branch and a deep muscular branch). It leaves the canal through the adductor hiatus to continue as the [[Popliteal artery]]. |
| **Femoral Vein** | Lies posterior to the femoral artery in the upper part of the canal and becomes posterolateral to it in the lower part. |
| **Saphenous nerve** | The longest cutaneous branch of the femoral nerve. It crosses the femoral artery anteriorly from lateral to medial. It leaves the canal by piercing its fibrous roof. |
| **Nerve to Vastus Medialis** | Descends lateral to the femoral artery and enters the vastus medialis muscle to supply it. |
| **Obturator Nerve Branches** | **Anterior division:** Emerges at the lower border of adductor longus, contributes to the subsartorial plexus, and ends by supplying the femoral artery.<br>**Posterior division:** Runs on the anterior surface of the adductor magnus, accompanying the vessels to supply the knee joint. |

*Mnemonic for main contents:* **F**emales **V**ery **S**eldom **N**ag **O**bjectively
*   **F**emoral artery
*   **F**emoral **V**ein
*   **S**aphenous nerve
*   **N**erve to vastus medialis
*   **O**bturator nerve branches 

#### Clinical Anatomy
*   **Hunter’s Operation:** The canal is named after the renowned Scottish surgeon John Hunter (1729–1793). He historically performed surgical ligation of the femoral artery within this canal for the treatment of popliteal aneurysms. Ligation here is advantageous because the rich anastomoses around the knee joint maintain adequate collateral blood supply to the leg.
*   **Saphenous Nerve Entrapment:** As the saphenous nerve leaves the adductor canal and pierces the deep fascia (fascia lata), it can be subjected to entrapment neuropathy. This leads to shooting pain, tingling, or numbness along the medial aspect of the knee, leg, and foot.
*   **Surgical Exposure:** The adductor canal provides a safe and accessible surgical window for exposing and accessing the femoral artery during various vascular procedures.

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
