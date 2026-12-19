---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 846
---

# Dorsalis Pedis Artery

### Dorsalis Pedis Artery (Dorsal Artery of the Foot)

The dorsalis pedis artery is the chief palpable artery of the dorsum of the foot, serving as the direct anatomical continuation of the [[anterior tibial artery]]. 

#### Beginning, Course, and Termination
*   **Beginning:** It begins anterior to the ankle joint, midway between the medial and lateral malleoli. 
*   **Course:** It passes forwards along the medial side of the dorsum of the foot to reach the proximal end of the first intermetatarsal space. 
*   **Termination:** It dips downwards into the sole between the two heads of the first dorsal interosseous muscle, where it ends by joining the lateral plantar artery to complete the deep [[plantar arterial arch]].

> [!warning] Diagram Alert
> course and branches of the dorsalis pedis artery on the dorsum of the foot

#### Anatomical Relations
The artery is strategically positioned and accompanied by venae comitantes and nerves. Its relations on the dorsum of the foot are as follows:

| Aspect | Anatomical Structures |
| :--- | :--- |
| **Superficial (Anterior)** | Skin, fasciae, inferior extensor retinaculum, and (near its termination) the extensor hallucis brevis muscle. |
| **Deep (Posterior)** | Talocrural articular capsule, talus, navicular bone, intermediate cuneiform bone, and their associated ligaments. |
| **Medial** | Tendon of the [[extensor hallucis longus]] muscle. |
| **Lateral** | First tendon of the extensor digitorum longus muscle and the medial terminal branch of the [[deep peroneal nerve]] (deep fibular nerve). |

#### Branches
The dorsalis pedis artery gives off several branches to supply the tarsal joints, muscles of the dorsum, and the digits:
1.  **Lateral Tarsal Artery:** A large branch arising over the navicular bone. It passes deep to the extensor digitorum brevis (supplying it) and ends in the lateral malleolar anastomotic network.
2.  **Medial Tarsal Branches:** Two to three small twigs that join the medial malleolar network.
3.  **Arcuate Artery:** Arises near the medial cuneiform bone and runs laterally across the bases of the metatarsals, deep to the extensor tendons. It gives off the *second, third, and fourth dorsal metatarsal arteries*, which subsequently divide into dorsal digital branches for the adjoining toes.
4.  **First Dorsal Metatarsal Artery:** Arises just before the dorsalis pedis dips into the sole. It runs on the first dorsal interosseous muscle and divides to supply the medial side of the great toe and the adjacent sides of the first and second toes.
5.  **Deep Plantar Artery:** The terminal branch that passes into the sole to complete the deep plantar arch.
6.  **Cutaneous Branches:** Small direct cutaneous branches supply the skin of the dorsal foot between the extensor retinaculum and the first web space (can be utilized for fasciocutaneous flaps).

**Mnemonic to remember the branches of the Dorsalis Pedis Artery:**
**L**et **M**e **A**lways **F**eel **D**orsalis!
*   **L**ateral tarsal artery
*   **M**edial tarsal branches
*   **A**rcuate artery
*   **F**irst dorsal metatarsal artery
*   **D**eep plantar artery (terminal branch)

#### Clinical Anatomy
*   **Arterial Palpation (Dorsalis Pedis Pulse):** The pulse is easily palpated on the dorsum of the foot against the underlying tarsal bones. The examining fingers are placed just lateral to the tendon of the extensor hallucis longus (between it and the extensor digitorum longus). 
*   **Vascular Assessment:** Palpation of this artery is a routine clinical step in assessing patients with peripheral arterial diseases (vaso-occlusive diseases) or impaired lower limb circulation.
*   **Congenital Absence:** The dorsalis pedis artery is congenitally absent or significantly reduced in size in approximately 14% of subjects. In such cases, the blood supply to the dorsum of the foot is usually replaced by an enlarged perforating branch of the fibular (peroneal) artery.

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
