---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1124
---
# Cervical Sympathetic Chain

### Anatomy of the Cervical Sympathetic Chain

The cervical sympathetic chain (or trunk) is a paired, ganglionated nerve tract situated bilaterally in the neck. Although there are eight cervical spinal nerves, there are theoretically only three cervical sympathetic ganglia due to the embryological fusion of the original eight ganglia. 

**Location and Relations**
*   **Anteriorly:** Internal carotid artery, common carotid artery, and the [[carotid sheath]].
*   **Posteriorly:** Prevertebral fascia, longus capitis and longus cervicis muscles, and the transverse processes of the lower six cervical vertebrae.

> [!warning] Diagram Alert
> illustration of the cervical sympathetic chain in the neck demonstrating the superior, middle, and inferior ganglia, the ansa subclavia looping around the subclavian artery, and the cardiac branches descending into the thorax

### The Cervical Sympathetic Ganglia

The cervical sympathetic chain features three distinct ganglia: the superior, middle, and inferior ganglia. Because the sympathetic outflow is strictly thoracolumbar (T1-L2), these cervical ganglia receive their preganglionic fibers from the upper thoracic spinal segments (T1-T5) via the sympathetic chain.

#### 1. Superior Cervical Ganglion
*   **Size and Shape:** It is the largest of the three ganglia, spindle-shaped, and approximately 2.5 cm long. 
*   **Formation:** Formed by the fusion of the upper four (C1–C4) cervical ganglia.
*   **Situation:** Located just below the skull, opposite the C2 and C3 vertebrae, behind the carotid sheath and in front of the prevertebral fascia (longus capitis).
*   **Communications:** It communicates with cranial nerves IX, X, and XII, as well as the external and recurrent laryngeal nerves.
*   **Branches:**
    *   *Grey rami communicantes:* Pass to the ventral rami of the upper four cervical nerves (C1–C4).
    *   *Arterial branches:* The internal carotid nerve arises from its upper end and forms a plexus around the internal carotid artery. Other branches travel along the common and external carotid arteries.
    *   *Visceral branches:* Pharyngeal branches join the pharyngeal plexus.
    *   *Cardiac branch:* The superior cervical cardiac branch descends to the heart. The right branch goes to the deep cardiac plexus, while the left branch goes to the superficial cardiac plexus.

#### 2. Middle Cervical Ganglion
*   **Size and Shape:** Very small, and may sometimes be absent or divided into smaller parts.
*   **Formation:** Formed by the fusion of the fifth and sixth (C5–C6) cervical ganglia.
*   **Situation:** Lies in the lower part of the neck, in front of the C6 vertebra, just above the inferior thyroid artery and behind the carotid sheath.
*   **Unique Feature:** It connects to the inferior cervical ganglion directly, as well as via a nerve loop that winds around the subclavian artery, known as the ansa subclavia.
*   **Branches:**
    *   *Grey rami communicantes:* Pass to the fifth and sixth cervical nerves (C5–C6).
    *   *Arterial branches:* Accompany the inferior thyroid artery.
    *   *Cardiac branch:* The middle cervical cardiac branch (both right and left) passes to the deep cardiac plexus.

#### 3. Inferior Cervical Ganglion
*   **Size and Shape:** Irregular in shape. In about 80% of individuals, it fuses with the first thoracic ganglion to form the large, star-shaped **stellate ganglion** (cervicothoracic ganglion).
*   **Formation:** Formed by the fusion of the seventh and eighth (C7–C8) cervical ganglia.
*   **Situation:** Situated between the base of the transverse process of the C7 vertebra and the neck of the first rib, lying behind the vertebral artery.
*   **Branches:**
    *   *Grey rami communicantes:* Pass to the seventh and eighth cervical nerves (C7–C8).
    *   *Arterial branches:* Form plexuses around the subclavian and vertebral arteries.
    *   *Cardiac branch:* The inferior cervical cardiac branch (both right and left) passes to the deep cardiac plexus.

### Summary Table of Ganglionic Branches

| Ganglion | Origin (Fusion) | Grey Rami Communicantes | Arterial Branches | Visceral / Cardiac Branches |
| :--- | :--- | :--- | :--- | :--- |
| **Superior** | C1–C4 | To C1, C2, C3, C4 spinal nerves | Internal, external, and common carotid arteries | Pharynx; Superior cervical cardiac nerve |
| **Middle** | C5–C6 | To C5, C6 spinal nerves | Inferior thyroid artery | Middle cervical cardiac nerve |
| **Inferior** | C7–C8 | To C7, C8 spinal nerves | Subclavian and vertebral arteries | Inferior cervical cardiac nerve |

### Clinical Anatomy

**Horner's Syndrome**
Damage or compression to the cervical sympathetic trunk—often at the level of the stellate ganglion (e.g., due to a Pancoast tumor at the apex of the lung or trauma) interrupts the sympathetic nerve supply to the head and neck. This clinical presentation is known as [[Horner's syndrome]], characterized by the following ipsilateral signs:
1.  *Ptosis:* Partial drooping of the upper eyelid due to paralysis of the superior tarsal (Müller's) muscle.
2.  *Miosis:* Constriction of the pupil due to unopposed parasympathetic action on the sphincter pupillae after paralysis of the dilator pupillae.
3.  *Anhydrosis:* Loss of sweating on the face and neck due to denervation of sweat glands.
4.  *Enophthalmos:* Retraction or sinking of the eyeball into the orbit.
5.  *Loss of ciliospinal reflex:* Pinching the skin on the nape of the neck fails to produce pupillary dilation.
6.  *Facial flushing:* Vasodilation of arterioles due to loss of sympathetic vasoconstrictor tone.

**Stellate Ganglion Block and Sympathectomy**
The stellate ganglion can be surgically removed or injected with local anesthetics to temporarily or permanently block sympathetic output. This is often performed to relieve severe vasospasm in the upper limb (e.g., Raynaud's disease) or intractable angina pectoris. However, this procedure consistently results in an ipsilateral Horner's syndrome.

### Mnemonic
To easily recall the Grey Rami Communicantes distribution of the cervical sympathetic ganglia:
*   **S**uperior Ganglion = **1-4** (*Superior has four*)
*   **M**iddle Ganglion = **5-6** (*Middle has two*)
*   **I**nferior Ganglion = **7-8** (*Inferior has two*)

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
