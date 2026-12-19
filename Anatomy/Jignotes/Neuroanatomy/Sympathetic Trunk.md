---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1014
---
# Sympathetic Trunk

The Sympathetic trunk is a major paired, ganglionated chain of the autonomic nervous system that extends the entire length of the vertebral column, from the base of the skull down to the coccyx. Inferiorly, the two trunks converge and fuse anterior to the coccyx to form a single, midline terminal ganglion known as the Ganglion impar. 

### Structural Connections
The sympathetic trunk connects with the central nervous system and peripheral nerves via two types of communicating branches (rami communicantes):

*   **White Rami Communicantes:** These carry myelinated, preganglionic sympathetic fibers from the lateral gray horns of the spinal cord to the sympathetic trunk. Because the sympathetic outflow is strictly thoracolumbar, white rami are restricted to spinal nerves T1 through L2. 
*   **Gray Rami Communicantes:** These carry unmyelinated, postganglionic sympathetic fibers from the sympathetic ganglia to all 31 pairs of spinal nerves. They distribute vasomotor, sudomotor, and pilomotor fibers to the blood vessels, sweat glands, and arrector pili muscles of the body wall and limbs.

> [!warning] Diagram Alert
> layout of the sympathetic trunk from the cervical region to the ganglion impar including white and gray rami communicantes

### Regional Subdivisions

#### 1. Cervical Part
Located posteromedial to the carotid sheath and anterior to the prevertebral fascia, this part of the trunk has three ganglia, formed by the fusion of the original eight embryonic segmental ganglia.
*   **Superior Cervical Ganglion:** The largest of the three, it is spindle-shaped (about 2.5 cm long) and located near the C2-C3 vertebrae. It sends gray rami communicantes to the C1-C4 spinal nerves.
*   **Middle Cervical Ganglion:** The smallest ganglion, generally located at the level of the C6 vertebra. It provides gray rami to the C5 and C6 nerves.
*   **Inferior Cervical Ganglion:** Located near the C7 vertebra. It is very frequently fused with the first thoracic ganglion to form the cervicothoracic or Stellate ganglion. It gives gray rami to the C7 and C8 nerves.
*   *Branches of Cervical Ganglia:* Include arterial branches (forming plexuses around the internal carotid, external carotid, and vertebral arteries), cardiac branches to the heart, and communications to several cranial nerves.

#### 2. Thoracic Part
Typically consists of 11 to 12 ganglia situated anterior to the heads of the ribs.
*   Receives white rami from T1 to T12 and gives gray rami to all thoracic spinal nerves.
*   *Splanchnic Nerves:* Certain preganglionic fibers pass completely through the thoracic ganglia without synapsing to form the splanchnic nerves, which supply abdominal viscera.
    *   *Greater splanchnic nerve:* Originates from T5-T9 ganglia.
    *   *Lesser splanchnic nerve:* Originates from T10-T11 ganglia.
    *   *Least splanchnic nerve:* Originates from T12 ganglion.

#### 3. Lumbar (Abdominal) Part
Consists of 4 ganglia located anterolateral to the bodies of the lumbar vertebrae, running along the medial border of the psoas major muscle.
*   Only the upper two lumbar ganglia receive white rami communicantes (from L1 and L2).
*   Sends gray rami communicantes to the lumbar spinal nerves and visceral branches to the aortic and hypogastric plexuses.

#### 4. Pelvic (Sacral) Part
Located anterior to the sacrum, immediately medial to the ventral sacral foramina.
*   Typically contains 4 ganglia on each side.
*   Sends gray rami communicantes to the sacral and coccygeal spinal nerves, and contributes branches to the pelvic plexuses.

### Comparison of Rami Communicantes

| Feature | White Rami Communicantes | Gray Rami Communicantes |
| :--- | :--- | :--- |
| **Fiber Type** | Preganglionic sympathetic fibers | Postganglionic sympathetic fibers |
| **Myelination** | Myelinated (appear white) | Unmyelinated (appear gray) |
| **Extent** | Restricted to T1–L2 spinal nerves | Present in all 31 pairs of spinal nerves |
| **Direction** | From spinal nerve to sympathetic trunk | From sympathetic trunk to spinal nerve |

### Clinical Anatomy

*   **[[Horner's syndrome]]:** Interruption of the sympathetic pathway in the neck (e.g., lesion of the cervical sympathetic trunk or stellate ganglion) removes sympathetic tone to the head and neck. 
    *   *Mnemonic for Clinical Features:* **MAPLE**
        *   **M**iosis: Constriction of the pupil due to unopposed parasympathetic action and paralysis of the dilator pupillae.
        *   **A**nhydrosis: Absence of sweating on the affected side of the face.
        *   **P**tosis: Partial drooping of the upper eyelid due to paralysis of the superior tarsal muscle (Müller's muscle).
        *   **L**oss of ciliospinal reflex.
        *   **E**nophthalmos: Apparent sinking of the eyeball into the orbit.
*   **Stellate Ganglion Block:** Local anesthetic can be injected around the stellate ganglion to cause vasodilation and improve blood supply to the upper limb, notably in vasospastic conditions like Raynaud's disease. 
*   **Lumbar Sympathectomy:** Surgical removal or ablation of the lumbar sympathetic ganglia (L2–L4) can be utilized to relieve severe arterial spasms and improve circulation to the lower limb in patients with Buerger's disease or other occlusive arterial diseases.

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
