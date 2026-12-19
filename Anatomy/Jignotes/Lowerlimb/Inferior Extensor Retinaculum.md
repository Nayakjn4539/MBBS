---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 780
---

# Inferior Extensor Retinaculum

The **inferior extensor retinaculum** is a localized, Y-shaped thickening of the [[deep fascia]] situated in front of the ankle joint and over the posterior part of the dorsum of the foot. It acts as a specialized pulley to prevent the bowstringing of the extensor tendons during movements of the foot and ankle.

#### Morphology and Attachments
The retinaculum is anatomically described as a "Y-shaped" band consisting of a lateral stem that bifurcates into two medial bands (upper and lower). The stem is approximately 1.5 cm wide. 

| Part of Retinaculum | Anatomical Attachment |
| :--- | :--- |
| **Stem** (Lateral) | Attached to the anterior non-articular part of the superior surface of the calcaneum, just in front of the sulcus calcanei. |
| **Upper Band** (Medial) | Passes upwards and medially to attach to the anterior border of the medial malleolus. |
| **Lower Band** (Medial) | Passes downwards and medially to wrap around the medial aspect of the foot, ultimately attaching to the plantar aponeurosis. |

> [!warning] Diagram Alert
> Y-shaped inferior extensor retinaculum on the dorsum of the foot showing its lateral stem medial bands and the structures passing underneath

#### Structures Passing Under the Retinaculum 
The retinaculum intimately relates to the extensor tendons, vessels, and nerves of the anterior compartment of the leg as they pass into the foot. 

*   **Relationship to the Stem:** The stem of the retinaculum forms a loop that physically encloses the tendons of the **extensor digitorum longus** and **peroneus tertius**, along with their shared synovial sheath.
*   **Relationship to the Upper Band:** The upper band splits to enclose the tendons of the **tibialis anterior** and **extensor hallucis longus**, along with their respective synovial sheaths.
*   **Relationship to the Lower Band:** The lower band passes *superficial* to the tendons of the tibialis anterior and extensor hallucis longus, as well as the [[dorsalis pedis artery]] and the [[deep peroneal nerve]].

#### Medial to Lateral Arrangement of Structures
When observing the structures passing deep to the extensor retinacula from the medial side to the lateral side, they are arranged in a highly specific order:
1.  Tendon of **Tibialis anterior**
2.  Tendon of **Extensor hallucis longus**
3.  **Anterior tibial artery** (which continues distally as the dorsalis pedis artery)
4.  **Deep peroneal nerve**
5.  Tendon of **Extensor digitorum longus**
6.  Tendon of **Peroneus tertius**

> **Mnemonic for Structures Under Extensor Retinacula:**
> **T**all **H**imalayas **A**re **N**ever **D**ry **P**laces
> * **T**ibialis anterior
> * **H**allucis longus (Extensor)
> * **A**rtery (Anterior tibial/Dorsalis pedis)
> * **N**erve (Deep peroneal)
> * **D**igitorum longus (Extensor)
> * **P**eroneus tertius

#### Surface Marking
To surface mark the inferior extensor retinaculum on the foot:
*   Draw a band (about 1.5 cm wide) representing the **stem**, extending medially from the anterior part of the upper surface of the calcaneus to a point just medial to the tendons of the extensor digitorum longus.
*   From this point, divide the band into two limbs. 
*   Draw the **upper limb** extending upwards and medially to the medial malleolus.
*   Draw the **lower limb** extending downwards and medially around the medial border of the foot.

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
