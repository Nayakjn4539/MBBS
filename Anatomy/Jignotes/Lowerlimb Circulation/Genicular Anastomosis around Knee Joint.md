---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 844
---

# Genicular Anastomosis around Knee Joint

The genicular anastomosis is a complicated arterial network situated around the [[Patella]], the lower end of the femur, and the upper end of the tibia. This network provides vital collateral circulation to bypass the knee joint during extreme flexion or in the event of primary vessel occlusion.

### Structural Organization

The anastomotic network is morphologically divided into two distinct layers:

- **Superficial network:** Situated in the superficial fascia around the patella and within the fat pad deep to the ligamentum patellae.
- **Deep network:** Lies directly on the bones of the femur and tibia, immediately surrounding their adjoining articular surfaces, and supplies the bone, articular capsule, and synovial membrane.

### Participating Arteries by Region

The arterial contributions are best understood by dividing them into four functional quadrants around the patellar and condylar regions:

**1. Medially and above the condyle (Superomedial)**

- Descending genicular branch of the [[Femoral artery]].
- Superior medial genicular artery (branch of the [[Popliteal artery]]).

**2. Medially and below the condyle (Inferomedial)**

- Saphenous branch of the descending genicular artery.
- Inferior medial genicular artery (branch of the popliteal artery).

**3. Laterally and above the condyle (Superolateral)**

- Descending branch of the lateral circumflex femoral artery (branch of the [[Profunda femoris artery]]).
- Superior lateral genicular artery (branch of the popliteal artery).

**4. Laterally and below the condyle (Inferolateral)**

- Inferior lateral genicular artery (branch of the popliteal artery).
- Anterior tibial recurrent artery (branch of the [[Anterior tibial artery]]).
- Posterior tibial recurrent artery (branch of the anterior tibial artery).
- Circumflex fibular artery (branch of the posterior tibial artery).

### Summary of Contributing Arteries

| Parent Artery               | Contributing Anastomotic Branches                                                           |
| :-------------------------- | :------------------------------------------------------------------------------------------ |
| **Femoral Artery**          | Descending genicular artery (and its saphenous branch)                                      |
| **Profunda Femoris Artery** | Descending branch of the lateral circumflex femoral artery                                  |
| **Popliteal Artery**        | Superior medial, superior lateral, inferior medial, and inferior lateral genicular arteries |
| **Anterior Tibial Artery**  | Anterior tibial recurrent and posterior tibial recurrent arteries                           |
| **Posterior Tibial Artery** | Circumflex fibular artery                                                                   |

### Connections and Configuration

The medial and lateral arterial branches establish robust **_longitudinal anastomoses_** on each respective side of the patella. These longitudinal networks are subsequently interconnected by **_transverse anastomoses_** running across the patella and just above the tibial tuberosity, ensuring a multidirectional and uninterrupted blood flow across the joint capsule.

### Mnemonic

To easily remember the five parent arteries providing branches to the genicular anastomosis, use the mnemonic:
**_"Five People Play Around Patella"_**

- **F** - **F**emoral artery
- **P** - **P**rofunda femoris artery
- **P** - **P**opliteal artery
- **A** - **A**nterior tibial artery
- **P** - **P**osterior tibial artery

> [!warning] Diagram Alert
> Arterial anastomoses around the knee joint showing the superficial and deep networks, longitudinal and transverse connections, and all participating branches from the five parent arteries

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
