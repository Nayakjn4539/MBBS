---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1145
---
# Chorda Tympani Nerve

The chorda tympani is a vital, functionally mixed branch of the [[facial nerve]] (Cranial Nerve VII) that traverses the middle ear and infratemporal fossa to deliver sensory and autonomic fibers to the oral cavity. 

#### Origin and Course
The nerve follows a complex, sinuous route through the temporal bone and the facial regions:

1. **Origin:** It arises in the vertical part of the facial canal, approximately 6 mm above the stylomastoid foramen.
2. **Entry into the Middle Ear:** It runs upwards and forwards in a bony canal to enter the cavity of the middle ear.
3. **Course within the Middle Ear:** 
   * It runs forwards in close relation to the inner surface of the [[tympanic membrane]].
   * It specifically lies behind the *pars flaccida* of the membrane. 
   * As it crosses the tympanic cavity, it passes **lateral** to the long process of the incus, but **medial** to the neck of the malleus. 
4. **Exit from the Skull:** The nerve leaves the middle ear by passing through the medial end of the petrotympanic fissure, located posterior to the capsule of the temporomandibular joint.
5. **Course in the Infratemporal Fossa:** 
   * Upon exiting the skull, it descends medial to the spine of the sphenoid bone, which it sometimes grooves. 
   * It lies posterolateral to the tensor veli palatini muscle.
   * It is crossed medially by the middle meningeal artery, the roots of the auriculotemporal nerve, and the inferior alveolar nerve.
6. **Termination:** It ultimately joins the posterior aspect of the [[lingual nerve]] at an acute angle deep within the infratemporal fossa.

> [!warning] Diagram Alert
> Course of the chorda tympani nerve from its origin in the facial canal through the middle ear and exiting the petrotympanic fissure to join the lingual nerve

#### Functional Components and Distribution
The chorda tympani utilizes the lingual nerve as a vehicle to reach its target organs in the floor of the mouth. 

| Functional Column | Type of Nerve Fibers | Distribution/Function |
| :--- | :--- | :--- |
| **Special Visceral Afferent (SVA)** | Special Sensory | Carries **taste** sensations from the anterior two-thirds of the tongue (excluding the circumvallate papillae). |
| **General Visceral Efferent (GVE)** | Preganglionic Parasympathetic | Carries secretomotor fibers that synapse in the [[submandibular ganglion]] to supply the submandibular, sublingual, and anterior lingual salivary glands. |

> **Mnemonic for Chorda Tympani functions:**
> **"Taste the Sweet Saliva"**
> **Taste** = Taste to the anterior 2/3 of the tongue.
> **Sweet Saliva** = Secretomotor to the **S**ubmandibular and **S**ublingual salivary glands.
> 
> **Mnemonic for its Middle Ear Relations:**
> **"M & M's Like Ice-cream"**
> **M**edial to **M**alleus (neck), **L**ateral to **I**ncus (long process).

#### Clinical Anatomy and Applied Aspects

* **Myringotomy and Iatrogenic Injury:** When draining pus from the middle ear (myringotomy), the surgical incision is classically made in the posteroinferior quadrant of the tympanic membrane. This positioning strictly avoids the upper aspect of the membrane where the chorda tympani nerve runs. Any surgical disease or intervention near the *pars flaccida* must be handled carefully to preserve the nerve.
* **Consequences of Injury:** Damage to the chorda tympani (e.g., during middle ear surgery) results in the ipsilateral loss of taste from most of the anterior two-thirds of the tongue, along with a marked decrease in salivation from the submandibular and sublingual glands. 
* **Spine of Sphenoid Fractures:** Because the nerve lies intimately medial to the spine of the sphenoid bone, any injury or fracture to this bony spine may involve the nerve, resulting in a loss of salivary secretion.
* **Lingual Nerve Lesions:** The anatomical level of a lingual nerve lesion dictates the clinical deficits. A lesion to the lingual nerve *proximal* to where the chorda tympani joins it will solely cause loss of general sensation to the anterior tongue. However, a lesion *distal* to their union in the infratemporal fossa will result in combined loss of general sensation, taste sensation, and parasympathetic glandular innervation.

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
