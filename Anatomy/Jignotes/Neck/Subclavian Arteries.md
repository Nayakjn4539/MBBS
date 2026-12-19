---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1126
---
# Subclavian Arteries

### Origin and Extent
The subclavian arteries are the principal arteries supplying the upper limbs, while also contributing significant blood supply to the neck and brain.
*   **Right Subclavian Artery:** Arises from the Brachiocephalic trunk posterior to the right sternoclavicular joint.
*   **Left Subclavian Artery:** Arises directly from the arch of the aorta in the superior mediastinum. It ascends and enters the neck posterior to the left sternoclavicular joint.
*   **Termination:** Both arteries arch laterally over the cervical pleura and apex of the lung, passing to the outer border of the first rib where they terminate by continuing as the [[Axillary artery]].

### Divisions
The subclavian artery is topographically divided into three parts by the [[Scalenus anterior]] muscle, which crosses anterior to it:
1.  **First Part:** Lies *medial* to the scalenus anterior muscle.
2.  **Second Part:** Lies *posterior* (deep) to the scalenus anterior muscle.
3.  **Third Part:** Lies *lateral* to the scalenus anterior muscle.

> [!warning] Diagram Alert
> Course and parts of the subclavian artery showing the scalenus anterior muscle dividing it into three parts along with its major branches

### Branches of the Subclavian Artery
The branches mostly arise from the first part of the artery. 

**Mnemonic:** To remember the branches of the subclavian artery, use **VITamin C & D**
*   **V** - Vertebral artery
*   **I** - Internal thoracic artery
*   **T** - Thyrocervical trunk
*   **C** - Costocervical trunk
*   **D** - Dorsal scapular artery

| Part of Subclavian Artery | Branches | Description / Sub-branches |
| :--- | :--- | :--- |
| **First Part** | **[[Vertebral artery]]** | First and largest branch; runs upwards through the foramina transversaria of C6-C1 vertebrae to supply the brain. |
| | **Internal thoracic artery** | Descends into the thorax to supply the anterior chest wall and breasts. |
| | **Thyrocervical trunk** | A short trunk that immediately divides into three branches: <br>1. *Inferior thyroid artery* <br>2. *Suprascapular artery* <br>3. *Transverse cervical artery* |
| **Second Part** | **Costocervical trunk** | (Note: Arises from the *first part* on the left side, and the *second part* on the right side). Divides into: <br>1. *Superior intercostal artery* <br>2. *Deep cervical artery* |
| **Third Part** | **Dorsal scapular artery** | Highly variable; occasionally arises directly from the 3rd part, or otherwise branches from the transverse cervical artery. |

### Important Relations in the Neck
The relations of the subclavian artery are complex due to the dense neurovascular structures packed in the root of the neck.

#### First Part
*   **Anterior:** Common carotid artery, vagus nerve, internal jugular vein, sternothyroid, sternohyoid, and sternocleidomastoid muscles. 
*   **Posterior (Posteroinferior):** Suprapleural membrane (Sibson's fascia), cervical pleura, and the apex of the lung.

#### Second Part
*   **Anterior:** Scalenus anterior muscle, right phrenic nerve (on the right side), and sternocleidomastoid.
*   **Posterior (Posteroinferior):** Cervical pleura and suprapleural membrane.

#### Third Part
*   **Anterior:** Skin, superficial fascia, platysma, supraclavicular nerves, deep cervical fascia. It is crossed by the external jugular vein, transverse cervical, and suprascapular veins. The nerve to subclavius descends anteriorly. The subclavian vein lies anteroinferiorly.
*   **Posterior:** Lower trunk of the Brachial plexus and the scalenus medius muscle.

### Applied Clinical Anatomy
*   **Arterial Compression:** The third part of the subclavian artery is the most superficial and can be effectively compressed against the upper surface of the first rib to control severe bleeding in the upper limb. Pressure is applied downwards, backwards, and medially in the angle between the clavicle and the sternocleidomastoid.
*   **Cervical Rib Syndrome:** An accessory cervical rib (arising from C7) can compress the subclavian artery and the lower trunk of the brachial plexus as they pass over it. This results in a diminished radial pulse, vascular insufficiency in the upper limb, and neurological deficits (Thoracic Outlet Syndrome).
*   **Scalenus Anterior Syndrome:** The artery and brachial plexus may get compressed between hypertrophied or spasmodic scalenus anterior and scalenus medius muscles, leading to decreased blood supply to the upper limb.
*   **Subclavian Steal Syndrome:** A narrowing or occlusion of the subclavian artery *proximal* to the origin of the vertebral artery can cause blood to flow retrogradely down the ipsilateral vertebral artery (stealing blood from the brain's circulation) to supply the upper limb. This presents with syncope/dizziness (vertebrobasilar insufficiency) coupled with a weak ipsilateral radial pulse.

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
