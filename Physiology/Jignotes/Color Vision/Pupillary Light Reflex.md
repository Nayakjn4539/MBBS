---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1435
---

# Pupillary Light Reflex

The Pupillary Light Reflex is an autonomic reflex that controls the diameter of the pupil in response to the intensity of light that falls on the [[retina]]. It helps in adapting to various levels of lightness and darkness. When light is shone into the eyes, the pupils constrict (*miosis*); conversely, in darkness, the reflex is inhibited, resulting in pupil dilation (*mydriasis*).

### Types of Pupillary Light Reflex
*   **Direct light reflex**: Constriction of the pupil in the eye into which light is directly shone.
*   **[[Consensual light reflex]]** (Indirect): Simultaneous constriction of the pupil in the contralateral (opposite) eye, even though it is not directly illuminated. This occurs because the afferent signal from one eye sends bilateral projections to the brainstem.

---

### Neuronal Pathway of the Light Reflex
The reflex arc involves an afferent sensory limb and an efferent motor limb. 

> [!warning] Diagram Alert
> Flowchart showing the afferent and efferent neuronal pathway of the pupillary light reflex from the retina to the sphincter pupillae muscle

**1. Afferent Limb (Sensory)**
*   Light strikes the retina, activating the photoreceptors (rods and cones).
*   The signal travels via the [[optic nerve]] (Cranial Nerve II) and optic tract.
*   Instead of going to the lateral geniculate body (the visual pathway), a few of these reflex fibers bypass it and project directly to the **pretectal nucleus** in the midbrain.

**2. Interneurons**
*   From the pretectal nucleus, secondary neurons send interneuronal projections to the **Edinger-Westphal nucleus** (the parasympathetic motor nucleus of the oculomotor nerve).
*   *Crucial Exam Point:* The fibers from each pretectal nucleus project **bilaterally** to both the ipsilateral and contralateral Edinger-Westphal nuclei. This bilateral decussation is the anatomical basis for the consensual light reflex.

**3. Efferent Limb (Motor)**
*   Preganglionic parasympathetic fibers travel from the Edinger-Westphal nucleus via the **oculomotor nerve** (Cranial Nerve III).
*   These fibers synapse in the **ciliary ganglion** located in the orbit.
*   Postganglionic parasympathetic fibers (via the short ciliary nerves) innervate the **sphincter pupillae muscle** of the iris.
*   Contraction of this smooth muscle leads to pupillary constriction.

> **Mnemonic for the Reflex Arc:**
> **"In on II, Out on III"** 
> (The afferent signal goes *IN* via Cranial Nerve **II**, and the efferent signal comes *OUT* via Cranial Nerve **III**).

---

### Applied Physiology and Clinical Significance

#### Lesions in the Reflex Pathway
Evaluating the direct and consensual light reflexes is a critical diagnostic tool in localizing brainstem or cranial nerve damage.

| Site of Lesion | Effect on Illuminated Eye (Direct) | Effect on Opposite Eye (Consensual) | Explanation |
| :--- | :--- | :--- | :--- |
| **Left Optic nerve (CN II)** | Absent | Absent | The afferent signal never reaches the brainstem. Neither eye constricts when light is shone in the *left* eye. (Shining light in the *right* eye produces normal direct and consensual reflexes). |
| **Left Oculomotor nerve (CN III)** | Absent | Present | The afferent signal reaches the brainstem and crosses over, but the left efferent limb is broken. The left pupil remains dilated, but the right pupil constricts normally. |

#### Argyll Robertson Pupil
An **[[Argyll Robertson pupil]]** is a hallmark clinical sign characterized by the loss of the pupillary light reflex while the accommodation (near) reflex remains fully intact. 
*   **Features:** The pupils are usually small, irregular, and bilateral. They do not constrict to light, but they constrict normally when the patient focuses on a near object.
*   **Pathophysiology:** Caused by localized damage to the pretectal nucleus or the fibers connecting it to the Edinger-Westphal nucleus. Because the accommodation pathway bypasses the pretectal area, it is spared.
*   **Clinical association:** Historically considered highly specific for late-stage [[neurosyphilis]] (*Tabes dorsalis*), though it can occasionally be seen in multiple sclerosis or diabetes.
*   *Mnemonic:* **Argyll Robertson Pupil (ARP)** = **A**ccommodation **R**eflex **P**resent (but light reflex absent). Often humorously referred to as the "Prostitute's Pupil" because it "accommodates but does not react."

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
