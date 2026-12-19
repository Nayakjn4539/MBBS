---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 151
---


# Staircase Phenomenon (Treppe)

### Definition and Overview
The staircase phenomenon, also widely known by its German translation **Treppe**, is a fundamental physiological property observed in cardiac muscle (as well as skeletal muscle). When a series of rapid, repeated electrical stimuli are applied to a resting muscle fiber at intervals of 1-2 seconds, the amplitude of the first few muscle twitches progressively increases in a step-wise fashion. 

This incremental contractile response continues for several beats until the muscle achieves a state of maximum, uniform tension, after which the contraction amplitude remains constant. Because the graphical recording of this increasing tension visually resembles a flight of stairs, it is termed the staircase phenomenon.

*Note: In cardiac muscle, this was first described in the frog's heart in 1871 and is historically referred to as the **Bowditch phenomenon**.*

### Mechanism of Action
The beneficial increase in muscle tension during Treppe occurs because a subsequent stimulus arrives during the relaxation phase of the preceding contraction. This rapid timing does not allow the muscle to completely return to its baseline state, leading to physiological alterations within the myocyte.

The incremental increase in contractility is primarily driven by four physiological factors:

| Factor | Physiological Change | Consequence on Muscle Contraction |
| :--- | :--- | :--- |
| **Calcium Ions ($Ca^{2+}$)** | **↑ Intracellular accumulation** | During rapid stimulation, the [[Release of Calcium Ions by Sarcoplasmic Reticulum\|sarcoplasmic reticulum]] cannot pump all the released [[calcium]] back before the next stimulus. $Ca^{2+}$ accumulates in the [[cytosol]], exposing more myosin-binding sites and increasing cross-bridge formation. |
| **Muscle Temperature** | **↑ Local temperature** | Repeated contractions generate heat. A warmer muscle has enhanced [[Enzyme regulation\|enzyme activity]] (e.g., myosin ATPase), leading to faster and more efficient [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]]. |
| **Muscle Viscosity** | **↓ Internal viscosity** | The increased temperature and movement physically reduce the internal friction (viscosity) of the muscle fibers, allowing them to slide past one another more easily. |
| **[[Catecholamines]]** | **↑ Local release** | Repeated stimulation triggers a local increase in catecholamine release, which binds to beta-adrenergic receptors to further augment the force of myocardial contraction. |

> [!warning] Diagram Alert
> Graph plotting muscle tension over time, showing individual muscle twitches with a step-wise (staircase) increase in amplitude for the first few stimuli, eventually leveling off to a constant, maximum plateau.

### Key Characteristics in Cardiac Muscle
*   **Stimulus Timing:** For the staircase phenomenon to occur, the interval between stimuli must be relatively short (typically 1 to 2 seconds). The second contraction must occur during the **relaxation phase** of the first one. 
*   **Plateau Phase:** The increase in contractile force is not infinite. After the first few stimuli, the tension reaches a maximum uniform level where the factors (like calcium ion release and reuptake) reach a new dynamic equilibrium.
*   **Differentiating from [[Tetanization]]:** Unlike skeletal muscle, cardiac muscle cannot be tetanized (locked into a continuous state of contraction) due to its exceptionally long Refractory Period. Therefore, Treppe represents an increase in individual twitch strength, *not* a fusion of twitches.

### 🧠 Mnemonic for Mechanisms of Treppe
To easily remember the four factors responsible for the beneficial effects of the staircase phenomenon, remember that during Treppe, the heart climbs **CCTV**:
*   **C** - **Calcium** levels increase inside the cell
*   **C** - **Catecholamines** are released
*   **T** - **Temperature** goes up
*   **V** - **Viscosity** goes down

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
