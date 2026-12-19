---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1437
---

# Accommodation Reflex

### Accommodation Reflex (Near Response)
The accommodation reflex is a coordinated visual reflex that occurs when the eyes shift their focus from a distant object to a near object. This reflex ensures that the image of the near object is sharply focused on the [[retina]] while simultaneously preventing [[diplopia]].

> [!warning] Diagram Alert
> Flowchart demonstrating the afferent and efferent neural pathways of the accommodation reflex

#### Components of the Near Response
To easily remember the distinct physiological events of the accommodation reflex, use the **3 C's** mnemonic. 

*Mnemonic:* **3 C's of Accommodation**
*   **C**onvergence of the eyes
*   **C**onstriction of the pupil
*   **C**ontraction of the [[Uveal Tract#Ciliary Muscle|ciliary muscle]]

| Component | Muscle Involved | Cranial Nerve Innervation | Purpose / Mechanism |
| :--- | :--- | :--- | :--- |
| **Convergence** | Medial rectus muscle | Oculomotor nerve (CN III) - Somatic motor | Rotates both eyes medially to keep the visual image focused on the corresponding points of the retina in both eyes. |
| **Pupillary Constriction** (Miosis) | Pupillary sphincter muscle | Oculomotor nerve (CN III) - Parasympathetic | Causes a mild degree of pupillary constriction to increase the depth of field and reduce spherical aberration by blocking peripheral light rays. |
| **Lens Accommodation** | Ciliary muscle | Oculomotor nerve (CN III) - Parasympathetic | Releases tension on the suspensory ligaments, allowing the [[lens]] to become more convex, thereby increasing its refractive power for near vision. |

#### Neural Pathway of the Accommodation Reflex
The accommodation reflex pathway involves a cortical loop, distinguishing it from the purely brainstem-mediated [[pupillary light reflex]].

**1. Afferent Pathway:**
*   Visual signals travel from the retina through the [[optic nerve]] (CN II), [[optic chiasm]], and [[optic tract]].
*   The afferent fibers synapse in the lateral geniculate nucleus of the [[thalamus]].
*   Signals then project via the optic radiation to the primary visual cortex in the occipital lobe.

**2. Cortical Integration:**
*   Information is relayed to the visual association cortex and the [[frontal eye field]] to coordinate eye movement and visual focus.
*   Descending fibers project back to the midbrain.

**3. Efferent Pathway:**
*   *For Accommodation and Pupillary Constriction (Parasympathetic):* Signals reach the Edinger-Westphal nucleus in the midbrain. Preganglionic parasympathetic fibers travel in the oculomotor nerve (CN III) to synapse in the ciliary ganglion. Postganglionic fibers innervate the ciliary muscle and the pupillary sphincter muscle.
*   *For Convergence (Somatic):* Signals reach the somatic motor neurons of the oculomotor nucleus, which travel via CN III to bilaterally innervate the medial rectus muscle.

#### Applied Physiology and Clinical Significance
*   **[[Argyll Robertson Pupil]]:** A classic clinical sign frequently observed in advanced (tertiary) [[syphilis]], particularly in patients suffering from [[tabes dorsalis]].
    *   *Features:* The pupil is typically very small and fails to constrict in response to light, but it maintains a normal pupillary constriction during the accommodation reflex. This uncoupling is known clinically as *light-near dissociation*.
    *   *Pathophysiology:* The destructive lesion typically involves the pretectal area (interrupting the input to the pupillary light reflex) but spares the visual pathway fibers projecting to the lateral geniculate nucleus and the subsequent cortical pathways that project back to the Edinger-Westphal nucleus.
    *   *Mnemonic:* The **Argyll Robertson Pupil** is known as the "Prostitute's Pupil" (It *accommodates* but does not *react*).
*   **[[Presbyopia]]:** With advancing age, the lens loses its natural elasticity. Even though the ciliary muscle contracts normally during the accommodation reflex, the lens fails to become sufficiently convex. This causes difficulty in reading, writing, and performing close work because the near point of vision recedes. It is corrected by using a convex lens to magnify near work.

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
