---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 833
---

# Femoral Vein

**Origin and Formation**
*   The femoral vein is the major deep vein of the lower limb. 
*   It begins as the direct upward continuation of the [[popliteal vein]] at the adductor hiatus (the opening in the adductor magnus muscle) at the lower end of the adductor canal.

**Course and Pathway**
*   From the adductor hiatus, it ascends through the adductor (Hunter’s) canal.
*   It then enters the femoral triangle, passing upwards through its apex towards its base.
*   In the upper part of the thigh, it is enclosed within the intermediate compartment of the [[femoral sheath]], situated between the femoral artery (lateral compartment) and the femoral canal (medial compartment).

**Termination**
*   The vein terminates by passing posterior to the [[inguinal ligament]], where it directly continues as the external iliac vein.

> [!warning] Diagram Alert
> course of the femoral vein from the adductor hiatus to the inguinal ligament showing its changing relationship with the femoral artery

**Changing Relationship with the Femoral Artery**
A highly tested anatomical concept is the changing positional relationship of the femoral vein to the femoral artery as it ascends through the thigh. As it travels upward, it spirals from the lateral side to the medial side of the artery.

| Level in the Thigh | Positional Relation to Femoral Artery |
| :--- | :--- |
| **Lower part** (Lower Adductor Canal) | **Lateral** to the femoral artery |
| **Middle part** (Upper Adductor Canal/Apex of Femoral Triangle) | **Posterior** to the femoral artery |
| **Upper part** (Base of Femoral Triangle/Behind Inguinal Ligament) | **Medial** to the femoral artery |

**Tributaries**
The femoral vein receives multiple tributaries, which largely correspond to the branches of the femoral artery:
1.  **Great saphenous vein:** The longest superficial vein of the body. It pierces the cribriform fascia at the saphenous opening to drain into the anterior aspect of the femoral vein.
2.  **Profunda Femoris Vein:** The major deep vein of the thigh that drains the thigh muscles and joins the femoral vein posteriorly, a few centimeters below the inguinal ligament.
3.  **Muscular veins:** Drain the surrounding muscles of the anterior and medial thigh.
4.  **Descending genicular vein:** Accompanies the descending genicular artery.

**Clinical Anatomy**
*   **Femoral Venipuncture and Catheterization:** The femoral vein provides central venous access. It is easily located in the femoral triangle by palpating the femoral artery pulse; the vein lies immediately *medial* to the pulsation just inferior to the inguinal ligament.
*   **Deep Vein Thrombosis (DVT):** The femoral vein is a common site for DVT. A thrombus here can dislodge and travel proximally, posing a high risk for a life-threatening pulmonary embolism. 
*   **Femoral Hernia Relation:** A femoral hernia protrudes into the femoral canal, which lies strictly *medial* to the femoral vein. The vein acts as the lateral anatomical boundary of the femoral ring.

**Mnemonic**
To remember the contents of the Femoral Triangle from medial to lateral, use the mnemonic **VAN**:
*   **V**ein (Femoral Vein - most medial)
*   **A**rtery (Femoral Artery)
*   **N**erve (Femoral Nerve - most lateral)
*(Note: The femoral canal/lymphatics sit medial to the vein, so the complete medial-to-lateral order is Canal, Vein, Artery, Nerve).*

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
