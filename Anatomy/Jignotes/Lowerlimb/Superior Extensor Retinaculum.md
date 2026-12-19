---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 779
---

# Superior Extensor Retinaculum

### Superior Extensor Retinaculum of the Lower Limb

The superior extensor retinaculum is a specialized, thickened band of deep fascia situated immediately proximal to the anterior aspect of the ankle joint. It functions to bind down the extensor tendons of the leg, preventing them from bowstringing during muscle contraction and dorsiflexion of the foot. 

#### Dimensions and Orientation
*   **Size:** It forms a broad transverse band that is approximately 3 cm wide vertically.
*   **Direction:** The retinaculum runs medially and slightly upwards across the front of the leg, just above the ankle joint.

#### Attachments
*   **Medial Attachment:** It attaches to the lower part of the anterior border of the [[tibia]].
*   **Lateral Attachment:** It attaches to the distal end of the anterior border of the [[fibula]], specifically at the anterior border of the triangular subcutaneous area just above the lateral malleolus.
*   **Fascial Continuities:** 
    *   *Proximal border:* Continuous with the deep fascia of the leg.
    *   *Distal border:* Connects to the inferior extensor retinaculum via dense connective tissue.
    *   *Medial and Lateral blending:* It blends medially with the upper border of the extensor retinaculum and laterally with the superior fibular retinaculum.

#### Anatomical Relations and Splitting
*   **Medial Splitting:** On its medial aspect, the retinaculum splits into two layers to completely enclose the tendon of the [[tibialis anterior]] muscle and its accompanying synovial sheath. *Note: The tibialis anterior tendon is the only extensor tendon that possesses a synovial sheath at the level of the superior extensor retinaculum*.
*   **Superficial Relations:** The superficial fibular nerve (superficial peroneal nerve) passes superficially over the retinaculum.
*   **Deep Relations:** All other anterior compartment tendons, vessels, and nerves pass deep to the retinaculum.

> [!warning] Diagram Alert
> diagram showing the attachments of the superior extensor retinaculum and the structures passing deep to it at the ankle joint

#### Structures Passing Deep to the Superior Extensor Retinaculum
The structures passing deep to the retinaculum from the medial side to the lateral side are organized in a specific order.

| Order (Medial to Lateral) | Structure |
| :--- | :--- |
| **1** | Tendon of Tibialis anterior (enclosed within the split of the retinaculum) |
| **2** | Tendon of Extensor hallucis longus |
| **3** | Anterior tibial artery |
| **4** | [[Deep peroneal nerve]] (deep fibular nerve) |
| **5** | Tendon of Extensor digitorum longus |
| **6** | Tendon of Peroneus tertius (fibularis tertius) |

> **Mnemonic to remember the structures from Medial to Lateral:**
> **T**all **H**imalayas **a**re **n**ever **d**ry **p**laces.
> *   **T**all = **T**ibialis anterior
> *   **H**imalayas = Extensor **H**allucis longus
> *   **a**re = **A**nterior tibial artery
> *   **n**ever = Deep peroneal **N**erve
> *   **d**ry = Extensor **D**igitorum longus
> *   **p**laces = **P**eroneus tertius

#### Clinical Anatomy
*   **Tenosynovitis:** Because the tibialis anterior is the only tendon with a synovial sheath at this level, inflammation of this sheath (tenosynovitis) can cause localized pain specifically at the level of the superior extensor retinaculum.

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
