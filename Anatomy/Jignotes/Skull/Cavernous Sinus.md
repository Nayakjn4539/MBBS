---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1061
---
# Cavernous Sinus

### Location and Extent
The cavernous sinus is a large, paired venous space situated in the middle cranial fossa, located on either side of the body of the sphenoid bone. It extends anteriorly from the superior orbital fissure to the apex of the petrous part of the temporal bone posteriorly. The average dimensions of the sinus are about 2 cm in length and 1 cm in width. 

### Structure and Formation
The interior of the sinus is crossed by numerous trabeculae, which divide it into smaller caverns and give it a spongy appearance, hence its name. 
*   **Floor and Medial Wall:** Formed by the endosteal layer of the dura mater. The medial wall is specifically formed where the meningeal layer remains attached to the [[pituitary gland]] and runs back towards the dorsum sellae.
*   **Roof and Lateral Wall:** Formed by the meningeal layer of the dura mater. 

### Relations of the Cavernous Sinus
*   **Superiorly:** Optic tract, optic chiasma, olfactory tract, [[internal carotid artery]], and the anterior perforated substance.
*   **Inferiorly:** Foramen lacerum and the junction of the body and the greater wing of the sphenoid bone.
*   **Medially:** The pituitary gland and the sphenoidal air sinus.
*   **Laterally:** The temporal lobe of the cerebrum with its uncus.

### Contents of the Cavernous Sinus
The contents are divided into structures passing through the center of the sinus and those embedded within its lateral wall. 
**Structures passing through the center of the sinus:**
*   Internal carotid artery (with its surrounding sympathetic plexus).
*   Abducent nerve (Cranial Nerve VI).
**Structures embedded in the lateral wall (from superior to inferior):**
*   Oculomotor nerve (Cranial Nerve III).
*   Trochlear nerve (Cranial Nerve IV).
*   Ophthalmic division of the trigeminal nerve (V1).
*   Maxillary division of the trigeminal nerve (V2).
![Structures passing through cavernous sinus|661](https://ars.els-cdn.com/content/image/1-s2.0-S0940960222001194-gr3.jpg)

> **Mnemonic for Cavernous Sinus Contents:** 
> **O TOM CAT**
> *   **O**culomotor nerve (III)
> *   **T**rochlear nerve (IV)
> *   **O**phthalmic nerve (V1)
> *   **M**axillary nerve (V2)
> *   **C**arotid artery (internal)
> *   **A**bducent nerve (VI)
> *   **T** (Nothing - used for completion)

### Tributaries (Inflow Channels)
The cavernous sinus receives venous blood from multiple sources:
*   **From the Orbit:** Superior ophthalmic vein, inferior ophthalmic vein, and central vein of the retina.
*   **From the Brain:** Superficial middle cerebral vein and inferior cerebral veins.
*   **From the Meninges:** Sphenoparietal sinus and middle meningeal vein.
### Drainage and Communications (Outflow Channels)
The sinus drains and communicates with several venous channels, creating significant pathways for potential spread of infection:
*   **To Transverse Sinus:** Drains posteriorly via the superior petrosal sinus.
*   **To Internal Jugular Vein:** Drains inferiorly via the inferior petrosal sinus.
*   **To pterygoid venous plexus:** Communicates via emissary veins passing through the foramen ovale, foramen spinosum, and foramen lacerum.
*   **To Facial Vein:** Communicates anteriorly via the superior ophthalmic vein and angular vein.
*   **Contralateral Communication:** The right and left cavernous sinuses communicate with each other across the midline via the anterior and posterior intercavernous sinuses and the basilar venous plexus.

### Applied Anatomy
*   **[[Cavernous Sinus Thrombosis]]:** Infections from the "dangerous area of the face", nasal cavities, or paranasal air sinuses can spread to the cavernous sinus through valveless venous communications (like the superior ophthalmic vein or pterygoid plexus). Due to the intercavernous sinuses, the thrombosis is almost always bilateral. Clinical features include severe pain in the eye and forehead (due to ophthalmic nerve involvement), ophthalmoplegia, internal strabismus, diplopia, and ptosis (due to CN III, IV, and VI involvement).
*   **Carotidocavernous Fistula:** Rupture of the internal carotid artery inside the cavernous sinus (often due to skull base fractures) causes high-pressure arterial blood to enter the venous sinus. This leads to a pulsating engorgement of the ophthalmic veins, clinically presenting as "pulsatile proptosis" (bulging of the eyeball that pulses in time with the heartbeat).
*   **Aneurysm of Internal Carotid Artery:** An expanding aneurysm within the sinus can compress the nerves within it. The abducent nerve (CN VI) is usually the first to be affected because it lies directly alongside the artery in the center of the sinus. This results in medial strabismus and diplopia due to paralysis of the lateral rectus muscle.
*  **Cavernous Sinus Thrombosis** leads to proptosis due to filling of orbit with blood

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
