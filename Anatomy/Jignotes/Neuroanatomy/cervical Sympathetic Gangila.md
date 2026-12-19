---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1015
---
# Cervical Sympathetic Ganglia

The cervical part of the [[sympathetic trunk]] consists of three ganglia, formed by the fusion of the original eight embryonic cervical ganglia. They are situated in the neck, lying posterior to the [[carotid sheath]] and anterior to the prevertebral fascia and prevertebral muscles (longus capitis and longus colli).

> [!warning] Diagram Alert
> coronal and sagittal views showing the three cervical sympathetic ganglia, their relationships to the cervical vertebrae, carotid sheath, and major arterial branches

#### General Relations of the Cervical Sympathetic Trunk
*   **Anterior:** Internal carotid artery, common carotid artery, carotid sheath, and inferior thyroid artery.
*   **Posterior:** Prevertebral fascia, longus capitis and longus cervicis muscles, and transverse processes of the lower six cervical vertebrae.

#### 1. Superior Cervical Ganglion
*   **Size and Shape:** It is the largest of the three ganglia, spindle-shaped, and approximately 2.5 cm long.
*   **Formation:** Formed by the fusion of the upper four cervical ganglia (C1–C4).
*   **Location:** Situated just below the skull, opposite the **C2 and C3** vertebrae.
*   **Branches:**
    1.  **Grey rami communicantes:** Pass to the ventral rami of the upper four cervical nerves (C1–C4).
    2.  **Arterial branches:** Forms the internal carotid nerve (which travels superiorly to form the internal carotid plexus) and supplies branches along the common and external carotid arteries.
    3.  **Cranial nerve communications:** Joins cranial nerves IX, X, XI, and XII.
    4.  **Visceral branches:** Supplies the pharynx and the heart (superior cervical cardiac branch to the cardiac plexus).

#### 2. Middle Cervical Ganglion
*   **Size and Shape:** The smallest of the three ganglia; sometimes absent.
*   **Formation:** Formed by the fusion of the 5th and 6th cervical ganglia (C5–C6).
*   **Location:** Usually located at the level of the cricoid cartilage (**C6** vertebra).
*   **Branches:**
    1.  **Grey rami communicantes:** Pass to the ventral rami of the 5th and 6th cervical nerves (C5–C6).
    2.  **Arterial branches:** Travel along the inferior thyroid artery.
    3.  **Visceral branches:** Supplies the thyroid gland and the heart (middle cervical cardiac branch).

#### 3. Inferior Cervical Ganglion
*   **Formation:** Formed by the fusion of the 7th and 8th cervical ganglia (C7–C8). Frequently fuses with the first thoracic (T1) ganglion to form the **stellate ganglion** (cervicothoracic ganglion).
*   **Location:** Situated between the base of the transverse process of the C7 vertebra and the neck of the first rib.
*   **Branches:**
    1.  **Grey rami communicantes:** Pass to the ventral rami of the 7th and 8th cervical nerves (C7–C8).
    2.  **Arterial branches:** Travel along the subclavian and vertebral arteries.
    3.  **Visceral branches:** Supplies the heart (inferior cervical cardiac branch).

#### Summary of Branches of the Cervical Sympathetic Ganglia

| Feature | Superior Cervical Ganglion | Middle Cervical Ganglion | Inferior Cervical Ganglion |
| :--- | :--- | :--- | :--- |
| **Grey Rami Communicantes** | Along C1–C4 nerves | Along C5–C6 nerves | Along C7–C8 nerves |
| **Arterial Branches** | Internal carotid, common carotid, external carotid | Inferior thyroid artery | Subclavian and vertebral arteries |
| **Cranial Nerves** | IX, X, XI, XII | None | None |
| **Visceral Branches** | Pharynx, heart | Thyroid, heart | Heart |

#### Clinical Anatomy
*   **[[Horner's syndrome]]:** Damage to the sympathetic trunk in the neck (e.g., from an apical lung tumor like a Pancoast tumor, trauma, or surgery) interrupts the sympathetic nerve supply to the head and neck.
*   **Stellate Ganglion Block:** Anesthetic blocks are sometimes administered to the stellate ganglion to relieve sympathetically maintained pain or vascular spasms in the upper limb. *Important Note:* The block is given at the level of the C6 vertebra (Chassaignac's tubercle) rather than C7 to avoid accidental puncture of the vertebral artery.

*Mnemonic for Horner's Syndrome Features:* **PAMELA**
*   **P** - *Ptosis* (partial drooping of the upper eyelid due to paralysis of Müller's muscle)
*   **A** - *Anhidrosis* (loss of sweating on the affected side of the face)
*   **M** - *Miosis* (constricted pupil due to paralysis of dilator pupillae)
*   **E** - *Enophthalmos* (apparent sinking of the eyeball)
*   **L** - *Loss* of ciliospinal reflex
*   **A** - *Arteriolar* vasodilation (flushed, warm face)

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
