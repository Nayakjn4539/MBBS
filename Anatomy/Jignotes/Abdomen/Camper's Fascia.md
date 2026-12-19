---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 567
---

# Camper's Fascia

**Anatomical Definition and Location**
Below the level of the umbilicus, the [[superficial fascia]] of the anterior abdominal wall divides into two distinct layers. **Camper's fascia** is the superficial fatty layer of this fascial arrangement. It lies immediately deep to the skin and rests superficial to the deep membranous layer, which is known as [[Scarpa's fascia]]. 

**Structural Characteristics and Continuities**
*   **Composition:** It consists primarily of adipose tissue (fat) and is only loosely attached to the overlying skin. 
*   **Continuity:** Unlike the deeper membranous layer, Camper's fascia is continuous with the general superficial fascia of the adjoining parts of the body, such as the thorax and the lower limbs. 

> [!warning] Diagram Alert
> transverse section of the anterior abdominal wall showing the layers from superficial to deep including skin fatty Campers fascia membranous Scarpas fascia and abdominal musculature

**Regional Modifications**
While Camper's fascia is predominantly fatty over the abdomen, its composition changes drastically as it continues into the external genitalia to prevent bulkiness and maintain specialized functions:

| Region | Characteristic Modification of Camper's Fascia |
| :--- | :--- |
| **Anterior Abdominal Wall** | Prominent superficial fatty layer. |
| **Penis** | Entirely devoid of fat. |
| **Scrotum** | The fat is completely replaced by the smooth muscle fibers of the dartos muscle. |

**Functions**
1.  **Tissue Mobility:** The loose connective tissue and fat allow the overlying skin to glide smoothly over the deeper musculature and structures of the abdominal wall.
2.  **Neurovascular Conduit:** It provides a passageway and protective padding for small blood vessels and cutaneous nerves that perforate the superficial fascia to supply the skin.
3.  **Fat Storage and Insulation:** It serves as a primary site for adipose tissue storage, providing thermal insulation and energy reserves.

**Mnemonic for Abdominal Fasciae**
To easily remember the order and nature of the two layers of the superficial fascia of the abdomen:
*   **"Camper is a Fat camper, while Scarpa wears a Membranous scarf."** 
*(Camper's fascia is the superficial **Fatty** layer; Scarpa's fascia is the deep **Membranous** layer).*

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
