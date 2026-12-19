---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1133
---
# Internal Jugular Vein

### Internal Jugular Vein (IJV)

The Internal Jugular Vein (IJV) is the largest vein of the head and neck. It collects venous blood from the brain, superficial parts of the face, and the neck, returning it to the systemic circulation.

#### Origin, Course, and Termination
*   **Origin:** It is the direct downward continuation of the **sigmoid sinus**. It begins at the posterior compartment of the **jugular foramen** at the base of the skull.
*   **Dilatations:**
    *   *Superior bulb:* A localized dilatation at its origin, lodged in the jugular fossa of the temporal bone.
    *   *Inferior bulb:* A smaller dilatation situated just above its termination, guarded by a pair of valves. 
*   **Course:** It descends vertically downwards through the lateral part of the neck. Throughout its course, it is enclosed within the thin lateral part of the [[carotid sheath]]. 
*   **Termination:** It ends behind the sternal extremity of the clavicle by joining the subclavian vein to form the brachiocephalic vein.

> [!warning] Diagram Alert
> Course, tributaries, and relations of the internal jugular vein in the neck

#### Anatomical Relations
The IJV travels securely within the neck, sharing the carotid sheath with major arteries and nerves.

*   **Medial Relations:** 
    *   Internal carotid artery (in the upper part)
    *   Common carotid artery (in the lower part)
    *   The [[vagus nerve]] (Cranial Nerve X) lies posteriorly in the groove between the IJV and the carotid arteries.
*   **Posterior Relations (Deep):** 
    *   Transverse process of the atlas (C1)
    *   Cervical plexus
    *   Scalenus anterior muscle
    *   First part of the subclavian artery
*   **Anterior/Superficial Relations:** 
    *   Overlapped by the sternocleidomastoid muscle throughout its course.
    *   Crossed by the accessory nerve (spinal part), which descends between the internal jugular vein and the internal carotid artery for some distance.
    *   The lower bulb lies deep to the *lesser supraclavicular fossa*, between the sternal and clavicular heads of the sternocleidomastoid.

#### Tributaries
The internal jugular vein receives several important tributaries along its cervical course. 

> **Mnemonic to remember the tributaries of the IJV:**
> *"**M**edical **S**chools **L**et **C**onfident **P**eople **I**n"*

| Mnemonic Letter | Tributary Name | Description |
| :--- | :--- | :--- |
| **M** | **M**iddle thyroid vein | Drains the thyroid gland; crosses the common carotid artery anteriorly. |
| **S** | **S**uperior thyroid vein | Drains the upper pole of the thyroid gland. |
| **L** | **L**ingual vein | Drains the tongue and oral cavity. |
| **C** | **C**ommon facial vein | Formed by the union of the anterior facial vein and the anterior division of the retromandibular vein. |
| **P** | **P**haryngeal veins | Drain the pharyngeal venous plexus. |
| **I** | **I**nferior petrosal sinus | Drains blood from the cavernous sinus; exits through the anterior part of the jugular foramen. |

#### Lymphatic Communications
At the angle of union between the left internal jugular vein and the left subclavian vein, the **thoracic duct** empties its contents into the venous system. On the right side, the **right lymphatic duct** opens in a similar manner at the junction of the right IJV and right subclavian vein.

#### Surface Marking
*   **Superior Point:** Marked on the neck just medial to the lobule of the ear.
*   **Inferior Point:** Marked at the medial (sternal) end of the clavicle.
*   **Line:** Joining these two points with a broad band represents the surface projection of the internal jugular vein.

#### Clinical Anatomy
*   **Jugular Venous Pulse (JVP):** Deep to the lesser supraclavicular fossa, the internal jugular vein is easily accessible for clinical examination. It provides a direct indication of right atrial pressure, making it highly valuable for recording JVP tracings.
*   **Central Venous Cannulation:** The IJV is frequently used for central venous access (e.g., for monitoring central venous pressure or administering irritating drugs). The needle is typically inserted in the triangular interval between the sternal and clavicular heads of the sternocleidomastoid muscle, aiming toward the ipsilateral nipple. 
*   **Congestive Heart Failure:** In [[congestive cardiac failure]] or any disease causing elevated central venous pressure, the IJV becomes markedly dilated, engorged, and visibly pulsating in the neck.
*   **Jugular Foramen Syndrome (Vernet's Syndrome):** Tumors or masses at the jugular foramen can compress the origin of the IJV along with Cranial Nerves IX, X, and XI, leading to ipsilateral paresis of the structures supplied by these nerves.

***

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
