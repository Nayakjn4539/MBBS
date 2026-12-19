---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 912
---

# Plantaris

### Plantaris Muscle Anatomy

The plantaris is a small, rudimentary muscle situated in the superficial group of the Posterior compartment of leg. It features a short, spindle-shaped muscle belly and a remarkably long, thin tendon that courses down the calf.

#### Attachments, Innervation, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Inferior part of the lateral supracondylar line of the femur and the oblique popliteal ligament of the knee. |
| **Insertion** | Posterior surface of the [[calcaneus]], inserting medial to the calcaneal (Achilles) tendon. |
| **Nerve Supply** | [[Tibial nerve]] (S1, S2). |
| **Blood Supply** | Sural branches of the popliteal artery and branches from the lateral superior genicular artery. |
| **Action** | Weakly plantar flexes the foot at the ankle joint and weakly flexes the leg at the knee joint. It acts as an accessory to the gastrocnemius. |

#### Key Anatomical Relations
*   **Popliteal Fossa:** The muscle belly of the plantaris, along with the lateral head of the gastrocnemius, forms the inferolateral boundary of the [[popliteal fossa]].
*   **Course of the Tendon:** The long tendon of the plantaris descends obliquely between the medial head of the gastrocnemius and the soleus muscle. 

#### Morphological and Clinical Importance
*   **Tendon Transplantation:** Because the plantaris is a rudimentary muscle that contributes minimally to lower limb mechanics, its long, high-tensile-strength tendon provides an excellent autograft source. It is frequently harvested by orthopedic surgeons for tendon transplantation and reconstructive surgeries elsewhere in the body.
*   **Freshman's Nerve:** Due to its long, thin, and pale appearance, first-year medical students commonly mistake the plantaris tendon for a nerve during cadaveric dissection.
*   **Evolutionary Significance:** Morphologically, the plantar aponeurosis in the sole of the foot is considered to be the distal, estranged part of the plantaris muscle. In some lower mammals, the plantaris is a continuous muscle-tendon unit that pulls directly on the plantar fascia.

> [!warning] Diagram Alert
> posterior view of the superficial muscles of the leg showing the plantaris belly and its long slender tendon descending between the gastrocnemius and soleus

#### Mnemonic
To remember the muscles of the superficial posterior compartment of the leg, use the mnemonic **GPS**:
*   **G**astrocnemius
*   **P**lantaris
*   **S**oleus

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
