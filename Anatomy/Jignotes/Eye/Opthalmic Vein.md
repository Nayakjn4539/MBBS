---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1204
---
# Opthalmic Vein

### Ophthalmic Veins

The ophthalmic veins are the primary venous drainage channels for the orbit and its contents. They are completely **valveless**, allowing blood to flow in either direction depending on pressure gradients. There are two major ophthalmic veins: the **Superior Ophthalmic Vein** and the **Inferior Ophthalmic Vein**. 

#### Superior Ophthalmic Vein
The superior ophthalmic vein is the largest and chief vein of the orbit. 
*   **Formation:** It is formed near the medial angle of the eye by the union of the supraorbital and supratrochlear veins.
*   **Course:** It runs backward, accompanying the ophthalmic artery. It crosses superior to the optic nerve and passes through the superior part of the Superior orbital fissure.
*   **Termination:** It drains posteriorly directly into the [[Cavernous sinus]].
*   **Major Communications:** It communicates extensively with the [[Facial vein]] anteriorly (via the angular vein). Because it is valveless, it serves as a major emissary-like channel connecting the extracranial venous system of the face with the intracranial dural venous sinuses. 

#### Inferior Ophthalmic Vein
The inferior ophthalmic vein is smaller and drains the lower structures of the orbit.
*   **Course:** It runs posteriorly in the lower part of the orbit, traveling below the optic nerve.
*   **Tributaries:** It receives venous blood from the lacrimal sac, the lower extraocular muscles (such as the inferior rectus and inferior oblique), and the lower eyelids.
*   **Termination:** It ends by either joining the superior ophthalmic vein or bypassing it to drain directly into the cavernous sinus.
*   **Major Communications:** It communicates inferiorly with the Pterygoid venous plexus via small venous branches that pass through the inferior orbital fissure.

### Comparison of Ophthalmic Veins

| Feature | Superior Ophthalmic Vein | Inferior Ophthalmic Vein |
| :--- | :--- | :--- |
| **Size** | Chief, largest vein of the orbit | Smaller, secondary vein |
| **Formation/Tributaries** | Supraorbital and supratrochlear veins | Lacrimal sac, lower orbital muscles, lower eyelid |
| **Position in Orbit** | Superior to the optic nerve | Inferior to the optic nerve |
| **Passes Through** | Superior orbital fissure | Superior orbital fissure (to cavernous sinus) & Inferior orbital fissure (to pterygoid plexus) |
| **Major Communication** | Facial vein (via angular vein) | Pterygoid venous plexus |
| **Termination** | Cavernous sinus | Cavernous sinus (directly or via superior ophthalmic vein) |

> [!warning] Diagram Alert
> venous drainage of the orbit and anastomotic connections to the cavernous sinus and facial vein

### Applied/Clinical Anatomy
*   **Cavernous Sinus Thrombosis:** Because the ophthalmic veins are valveless, they act as a direct conduit between the superficial face and the deep cranial cavity. Infections from the "dangerous area of the face" (such as a boil or infected acne on the upper lip or nose) can travel via the facial vein -> angular vein -> superior ophthalmic vein -> cavernous sinus. This retrograde spread of infection can result in a fatal cavernous sinus thrombosis.
*   **Pulsatile Proptosis:** In the event of an internal carotid artery rupture within the cavernous sinus (carotid-cavernous fistula), arterial blood under high pressure reverses into the ophthalmic veins. This causes the veins to become severely engorged, leading to a pulsating, bulging eyeball (proptosis) and severe conjunctival swelling.

***

**Mnemonic to remember the pathway of infection spread to the brain:**
*“**F**ace **A**nd **S**inuses **C**an **T**hrombose”*
*   **F**acial vein
*   **A**ngular vein
*   **S**uperior ophthalmic vein
*   **C**avernous sinus
*   **T**hrombosis 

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
