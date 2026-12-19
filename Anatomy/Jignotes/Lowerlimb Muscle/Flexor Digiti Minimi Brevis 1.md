---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 919
---

# Flexor Digiti Minimi Brevis 1

### Flexor Digiti Minimi Brevis (Foot)

The **flexor digiti minimi brevis** is an intrinsic muscle of the plantar aspect of the lower limb. It is situated in the **third layer** of the sole of the foot and is dedicated to the movement of the little toe (fifth digit). 

#### Anatomical Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | • Base of the fifth metatarsal bone <br> • Fibrous sheath of the tendon of the [[peroneus longus]] |
| **Insertion** | Lateral side of the base of the proximal phalanx of the little toe |

#### Neurovascular Supply

| Feature | Description |
| :--- | :--- |
| **Nerve Supply** | Superficial branch of the [[lateral plantar nerve]] (Spinal segments S2, S3) |
| **Blood Supply** | Branches of the lateral plantar artery |

#### Actions and Functions
*   **Primary Action:** Flexes the little toe at the metatarsophalangeal joint.
*   **Dynamic Support:** Like other intrinsic muscles of the sole, it actively contributes to the maintenance of the lateral longitudinal arch of the foot during the stance phase of walking and running.

> [!warning] Diagram Alert
> illustration showing the plantar surface of the foot highlighting the third layer of muscles specifically the flexor digiti minimi brevis with its origin and insertion

#### Topographical Relations (Third Layer of the Sole)
The flexor digiti minimi brevis is confined to the metatarsal region of the foot. It lies deep to the second layer of the sole (which consists of the long flexor tendons, lumbricals, and flexor digitorum accessorius) and superficial to the fourth layer (interossei). 

The muscles residing alongside it in the third layer include:
1.  **Flexor hallucis brevis** (located medially)
2.  **Adductor hallucis** (oblique and transverse heads, located centrally)
3.  **Flexor digiti minimi brevis** (located laterally)

*Mnemonic to easily remember the 3rd layer of the sole:*
**"Three FAF"** (3 for the 3rd layer)
*   **F**lexor hallucis brevis
*   **A**dductor hallucis
*   **F**lexor digiti minimi brevis

*(You can also just remember: **"Two Flexors and an Adductor"**)*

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
