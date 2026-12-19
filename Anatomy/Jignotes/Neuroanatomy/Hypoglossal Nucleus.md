---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 963
---
# Hypoglossal Nucleus

### The Hypoglossal Nucleus (Cranial Nerve XII Nucleus)

**Location and Topography**
*   The hypoglossal nucleus is a prominent motor nucleus situated in the [[medulla oblongata]].
*   It is an elongated column of cells, measuring approximately 2 cm in length, that extends through both the closed (caudal) and open (cranial) parts of the medulla.
*   In the upper (open) medulla, it is positioned superficially in the central gray matter beneath the floor of the [[fourth ventricle]], deep to a surface elevation known as the hypoglossal triangle (or trigone).
*   It lies close to the median plane, in a paramedian position, just medial to the dorsal nucleus of the vagus nerve.

**Development and Functional Column**
*   **Embryology:** The nucleus develops from the basal lamina (basal plate) of the myelencephalon.
*   **Functional Column:** It belongs to the General Somatic Efferent (GSE) functional column. The nucleus provides motor innervation to skeletal muscles derived from the occipital myotomes.

> [!warning] Diagram Alert
> Transverse section of the medulla oblongata at the level of the olive showing the paramedian position of the hypoglossal nucleus beneath the floor of the fourth ventricle, with emerging nerve fibers passing anteriorly between the pyramid and olive

**Morphology and Internal Organization**
The nucleus consists of large, multipolar motor neurons and displays a distinct musculotopic organization corresponding to the structural and functional divisions of the tongue musculature,:
*   **Dorsal/Dorsolateral subnuclei:** Contain the motor neurons that innervate the retrusor muscles of the tongue.
*   **Ventral/Ventromedial subnuclei:** Contain the motor neurons that innervate the primary protrusor muscle of the tongue, the [[genioglossus muscle]].

**Connections and Innervation**
The hypoglossal nucleus gives rise to the hypoglossal nerve (Cranial Nerve XII), which controls the shape and movements of the tongue by providing motor supply to all intrinsic and extrinsic muscles of the tongue *except* the palatoglossus (which is supplied by the cranial root of the accessory nerve via the vagus).

*Afferent Connections (Corticonuclear Fibers):*
The nucleus receives corticonuclear (corticobulbar) fibers from the precentral gyrus and adjacent areas. The pattern of these connections has profound clinical significance:

| Tongue Muscle Group | Corticonuclear (Corticobulbar) Innervation |
| :--- | :--- |
| **Genioglossus** (Protrusor) | Receives **only contralateral** corticonuclear fibers. |
| **Other Tongue Muscles** | Receive **bilateral** (both ipsilateral and contralateral) corticonuclear fibers. |

*Other Connections:* It may also connect with the cerebellum via the adjacent perihypoglossal nucleus, and integrates with the medullary reticular formation, the trigeminal sensory nucleus, and the nucleus tractus solitarius.

**Course of the Emerging Fibers**
Axons originating from the hypoglossal nucleus course anteriorly through the reticular formation of the medulla oblongata. They emerge as a series of 10 to 15 rootlets in the anterolateral sulcus, which is the distinct groove located between the pyramid and the olive. 

**Clinical Anatomy and Pathologies**

*Lower Motor Neuron (LMN) Lesion (Nuclear or Nerve Lesion)*
*   A lesion involving the hypoglossal nucleus or its emerging nerve fibers leads to ipsilateral flaccid paralysis, muscular atrophy, and fasciculations of the tongue musculature.
*   When the patient is asked to protrude the tongue, it deviates *toward the paralyzed (ipsilateral) side*. This occurs because the intact contralateral genioglossus muscle pushes the tongue to the weak side.

*Upper Motor Neuron (UMN) Lesion (Supranuclear Lesion)*
*   A lesion in the corticonuclear tract above the level of the nucleus produces tongue weakness without marked wasting or fasciculations (spastic paralysis).
*   Because the subnucleus for the genioglossus muscle receives *only* contralateral innervation, a unilateral UMN lesion causes the tongue to deviate *toward the opposite (contralateral) side* upon protrusion.

*Medial medullary syndrome (Dejerine Syndrome)*
*   This brainstem syndrome is typically caused by thrombosis or occlusion of the anterior spinal artery, which supplies the paramedian region of the medulla.
*   **Key Features:**
    *   *Ipsilateral paralysis of the tongue muscles* (due to ischemic damage to the hypoglossal nerve fibers or nucleus).
    *   *Contralateral hemiplegia* (due to damage to the corticospinal tract within the medullary pyramid).
    *   *Contralateral loss of vibration and position sense* (due to damage to the medial lemniscus).

*Mnemonic for Tongue Deviation in CN XII Lesions:*
**"Lick your wounds"** - In a lower motor neuron (LMN) lesion, the protruded tongue will point *toward* the side of the injured nerve or nucleus.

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
