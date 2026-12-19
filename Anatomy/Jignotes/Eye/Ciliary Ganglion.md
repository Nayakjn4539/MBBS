---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1202
---
# Ciliary Ganglion

**Definition and Key Features**

- The ciliary ganglion is a small, flat, reddish-grey peripheral parasympathetic ganglion measuring approximately 1–2 mm in diameter.
- It serves as a vital relay station for the parasympathetic secretomotor fibers destined for the intraocular muscles of the eye.
- Its neuronal cells are multipolar and generally larger than those found in typical autonomic ganglia.

**Location and Relations**

- **Situation:** It is located near the apex of the orbit.
- **Relations:** It lies sandwiched between the optic nerve (medially) and the tendon of the lateral rectus muscle (laterally). It is usually positioned just lateral to the ophthalmic artery.

**Attachments**
Like other parasympathetic ganglia of the head and neck, the ciliary ganglion has both a physical (topographical) and a functional attachment:

- **Topographical Attachment:** It is physically suspended from and attached to the Nasociliary nerve (a branch of the ophthalmic division of the trigeminal nerve).
- **Functional Attachment:** It is functionally connected to the Oculomotor nerve (CN III), from which it receives its preganglionic parasympathetic outflow.

---

### Roots of the Ciliary Ganglion

The ganglion receives three distinct roots at its posterior border. **Only the parasympathetic fibers relay (synapse) within this ganglion;** the sensory and sympathetic fibers simply pass through it without synapsing.

| Root Type                        | Source / Origin                                                               | Relay in Ganglion?                     | Area of Distribution                                |
| :------------------------------- | :---------------------------------------------------------------------------- | :------------------------------------- | :-------------------------------------------------- |
| **Parasympathetic (Motor) Root** | Nerve to the inferior oblique (from the inferior division of CN III)          | **Yes**                                | Ciliaris muscle (95%) & Sphincter pupillae (5%) |
| **Sympathetic Root**             | Plexus over the internal carotid artery (from the superior cervical ganglion) | No (fibers are already postganglionic) | Dilator pupillae and intraocular blood vessels      |
| **Sensory Root**                 | Nasociliary nerve (branch of V1)                                              | No                                     | General sensations from the entire eyeball          |

**1. Parasympathetic (Motor) Root Pathway:**

- Preganglionic parasympathetic fibers originate in the Edinger-Westphal nucleus of the midbrain.
- The fibers travel via the oculomotor nerve (CN III) and enter its inferior division.
- They branch off via the _nerve to the inferior oblique_ to enter the ciliary ganglion.
- Inside the ganglion, they synapse with postganglionic neurons. The newly formed postganglionic fibers leave the ganglion to supply the intrinsic eye muscles used for accommodation and light reflexes.

**2. Sympathetic Root Pathway:**

- Consists of postganglionic sympathetic fibers whose cell bodies lie in the superior cervical ganglion.
- The fibers ascend via the internal carotid plexus, pass through the ciliary ganglion without relaying, and supply the dilator pupillae muscle (to dilate the pupil).

**3. Sensory Root Pathway:**

- Derived from the nasociliary nerve, these fibers pass straight through the ganglion to carry general sensory information (pain, touch, temperature) from the cornea, iris, and other eyeball structures back to the brain.

---

### Branches and Distribution

- The ganglion gives off **8 to 12 short ciliary nerves** from its anterior aspect.
- These short ciliary nerves divide into 15 to 20 smaller branches that pierce the sclera in a ring-like formation around the entrance of the optic nerve.
- **Crucial Concept:** The short ciliary nerves are mixed nerves; they carry _all three types of fibers_ (postganglionic parasympathetic, postganglionic sympathetic, and general sensory) forward to the tissues of the eyeball.

---

### Clinical Anatomy & Applied Aspects

- **Oculomotor Nerve Injury:** A lesion to CN III or its inferior division interrupts the parasympathetic pathway to the ciliary ganglion. This causes paralysis of the ciliaris and sphincter pupillae muscles, leading to:
  - _Loss of pupillary light reflex:_ The pupil remains dilated (mydriasis) due to the unopposed action of the sympathetic nervous system on the dilator pupillae.
  - _Loss of accommodation:_ The ciliaris muscle cannot contract to thicken the lens for near vision.
- **Internal Ophthalmoplegia:** A condition in which the parasympathetic nerve supply to the sphincter pupillae and the ciliaris is lost, but the somatic innervation to the extraocular muscles is entirely spared.

_Mnemonic to remember the pathway of parasympathetic pupil control:_
**P**arasympathetic **P**uts **P**upils in **P**roportion (Parasympathetic root relays in the ganglion and constricts the pupil via the Sphincter pupillae).

> [!warning] Diagram Alert
> roots and branches of the ciliary ganglion showing parasympathetic sympathetic and sensory pathways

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
