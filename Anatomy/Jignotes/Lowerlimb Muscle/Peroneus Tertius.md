---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 902
---

# Peroneus Tertius

### Peroneus Tertius (Fibularis Tertius)

The **peroneus tertius** (also known as the fibularis tertius) is a slender muscle located in the anterior compartment of leg. Morphologically, it is often regarded as a separated, lower part of the extensor digitorum longus muscle. Despite its name sharing the "peroneus" (fibular) title with the muscles of the lateral compartment, its location, function, and innervation place it firmly within the anterior extensor group.

> [!warning] Diagram Alert
> Anterior compartment of the leg showing the origin, course, and insertion of the peroneus tertius muscle along with the extensor retinaculum

#### Anatomical Attachments and Innervation

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Distal one-fourth of the medial surface of the [[fibula]] and the adjoining interosseous membrane. |
| **Insertion** | Medial part of the dorsal surface of the base of the fifth metatarsal bone. |
| **Nerve Supply** | [[Deep peroneal nerve]] (Deep fibular nerve) with root values **L5, S1**. |
| **Blood Supply** | Anterior tibial artery and its perforating branches. |

#### Functional Actions
The muscle crosses anterior to the ankle joint and lateral to the subtalar joint axis, allowing it to perform two primary movements:
1. **Dorsiflexion of the foot:** Acting at the ankle joint, it works synergistically with the tibialis anterior, extensor hallucis longus, and extensor digitorum longus to lift the foot upwards.
2. **Eversion of the foot:** Acting at the subtalar and transverse tarsal joints, it assists the peroneus longus and peroneus brevis in turning the sole of the foot outwards. 

#### Important Anatomical Relations
* **Extensor Retinacula:** The tendon of the peroneus tertius descends into the foot by passing deep to both the **superior and inferior extensor retinacula**. 
* **Tendon Sheath:** It shares a common synovial sheath with the extensor digitorum longus as they pass under the inferior extensor retinaculum.
* **Muscular Relations:** It lies lateral to the extensor digitorum longus in the lower part of the leg.

#### Easy to Remember Mnemonic
To remember the order of structures passing under the extensor retinaculum of the ankle (from medial to lateral), use the mnemonic:
**T**all **H**imalayas **A**re **N**ever **D**ry **P**laces 
*   **T** = **T**ibialis anterior
*   **H** = Extensor **H**allucis longus
*   **A** = **A**nterior tibial artery
*   **N** = Deep peroneal **N**erve
*   **D** = Extensor **D**igitorum longus
*   **P** = **P**eroneus tertius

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
