---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 871
---

# Common Peroneal Nerve

### Origin and Root Value
*   **Root Value:** The common peroneal (fibular) nerve arises from the dorsal divisions of the ventral rami of the L4, L5, S1, and S2 segments of the spinal cord.
*   **Origin:** It is the smaller of the two terminal branches of the [[sciatic nerve]]. It usually begins in the lower third of the back of the thigh, at the superior angle of the [[popliteal fossa]].

### Course and Relations
*   **In the Popliteal Fossa:** The nerve descends obliquely along the lateral side of the popliteal fossa. It lies in the same superficial plane as the tibial nerve.
*   **Muscular Relations:** It courses along the medial border of the tendon of the biceps femoris muscle. It lies between the biceps femoris tendon and the lateral head of the gastrocnemius.
*   **At the Fibula:** It leaves the popliteal fossa, passes superficial to the lateral head of the gastrocnemius, and winds around the posterolateral aspect of the neck of the fibula. 
*   **Termination:** It pierces the deep fascia and passes deep to the upper fibers of the peroneus (fibularis) longus muscle, where it terminates by dividing into the superficial and deep peroneal nerves.

> [!warning] Diagram Alert
> flowchart showing the origin, course, branches, and terminal divisions of the common peroneal nerve

### Branches and Distribution

The common peroneal nerve gives off several branches before and during its course around the fibula, ultimately dividing into two major terminal branches. 

| Branch Type | Name of Branch | Distribution / Supply |
| :--- | :--- | :--- |
| **Muscular** | Branch to Short Head of Biceps Femoris | Supplies the short head of the biceps femoris (given off from the common peroneal part of the sciatic nerve in the thigh). |
| **Cutaneous** | Lateral Cutaneous Nerve of Calf | Supplies the skin over the upper lateral aspect of the leg. |
| **Cutaneous** | Sural Communicating Branch | Joins the sural nerve to supply the lateral side of the leg, lateral side of the foot, and the little toe. |
| **Articular** | Genicular Branches | Superior lateral genicular, inferior lateral genicular, and recurrent genicular nerves supplying the anterolateral capsule of the knee joint and the proximal tibiofibular joint. |
| **Terminal** | Superficial Peroneal Nerve | Motor: Lateral compartment of the leg (peroneus longus, peroneus brevis). Sensory: Skin of the lower leg and most of the dorsum of the foot. |
| **Terminal** | Deep Peroneal Nerve | Motor: Anterior compartment of the leg (tibialis anterior, extensor digitorum longus, extensor hallucis longus, peroneus tertius) and dorsum of foot (extensor digitorum brevis). Sensory: Skin of the 1st interdigital cleft. |

**Mnemonic for Terminal Branches & Compartments:** 
*“**Super Lateral, Deep Anterior**”* 
(The **Super**ficial peroneal nerve supplies the **Lateral** compartment; the **Deep** peroneal nerve supplies the **Anterior** compartment).

### Clinical Anatomy

*   **Palpation:** The common peroneal nerve can be easily palpated against the posterolateral side of the neck of the fibula.
*   **Vulnerability:** It is the most frequently injured nerve in the lower limb due to its relatively unprotected, superficial position as it winds around the neck of the fibula. It can be damaged by direct impact, compression injuries (e.g., tight casts), or fractures of the fibular neck.
*   **Foot drop:** A classic presentation of common peroneal nerve injury is "foot drop." This results from the paralysis of the dorsiflexors of the ankle (anterior compartment muscles supplied by the deep peroneal nerve), leaving the patient unable to lift the foot.
*   **Loss of Eversion:** Injury also paralyzes the evertors of the foot (lateral compartment muscles supplied by the superficial peroneal nerve).
*   **Intact Functions:** Because the tibial nerve is unaffected, plantar flexion and inversion of the foot remain normal, and the ankle jerk reflex remains intact.
*   **Sensory Deficits:** Sensation is lost over the lateral aspect of the leg and the dorsal surface of the foot.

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
