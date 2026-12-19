---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 442
---
# Thoracic Inlet

### Thoracic Inlet (Superior Thoracic Aperture)

The thoracic inlet represents the narrow upper open end of the thorax, which is continuous with the neck. It acts as a major gateway for vital structures passing between the head, neck, and the thoracic cavity.

#### Shape and Dimensions
*   **Shape**: It is typically kidney-shaped.
*   **Transverse diameter**: 10 to 12.5 cm.
*   **Anteroposterior diameter**: Approximately 5 cm.

#### Boundaries of the Thoracic Inlet
The boundaries of the thoracic inlet are formed by the surrounding bony ring:
*   **Anteriorly**: The upper border of the manubrium sterni.
*   **Posteriorly**: The superior surface of the body of the first thoracic vertebra (T1).
*   **On each side (Laterally)**: The [[first rib]] and its corresponding costal cartilage.

> [!warning] Diagram Alert
> bony boundaries of the thoracic inlet viewed from a superior perspective showing the T1 vertebra, first ribs, and manubrium sterni

#### Plane and Obliquity
*   The plane of the inlet is slanted, directed downwards and forwards with an obliquity of about 45 degrees.
*   Because of this slope, the anterior part of the inlet (upper border of the manubrium sterni) lies approximately 3.7 cm below the posterior part, aligning it horizontally with the upper border of the third thoracic vertebra (T3).

#### Partition of the Inlet
The inlet is divided into two lateral halves by the centrally placed viscera. Each lateral half is covered by a fascial layer known as Sibson’s fascia (also called the suprapleural membrane). This membrane acts as a tent over the [[cervical pleura]], separating the root of the neck from the thoracic cavity and providing rigidity to the thoracic inlet. 

---

### Structures Passing Through the Thoracic Inlet

The structures traversing the thoracic inlet can be categorized into viscera, major and minor vessels, nerves, and muscles.

*Mnemonic for major categories*: **V**ery **L**arge **S**nakes **N**ever **M**ove 
(**V**iscera, **L**arge vessels, **S**maller vessels, **N**erves, **M**uscles)

#### 1. Viscera
*   [[Trachea]]
*   [[Oesophagus]]
*   Apices of the lungs covered by cervical pleura
*   Remains of the thymus gland

#### 2. Large Vessels
*   **Arterial**: Brachiocephalic trunk (on the right), left common carotid artery, and left subclavian artery.
*   **Venous**: Right and left brachiocephalic veins.

#### 3. Smaller Vessels
*   Right and left internal thoracic arteries
*   Right and left superior intercostal arteries
*   Right and left first posterior intercostal veins
*   Inferior thyroid veins

#### 4. Nerves
*   Right and left phrenic nerves
*   Right and left vagus nerves (CN X)
*   Right and left sympathetic trunks
*   Right and left first thoracic nerves (T1), ascending across the first rib to join the brachial plexus

#### 5. Muscles
*   Sternohyoid muscle
*   Sternothyroid muscle
*   Longus colli muscle

> [!warning] Diagram Alert
> cross-sectional representation of the structures passing through the thoracic inlet, including the trachea, oesophagus, major vessels, and nerves

---

### Clinical Anatomy

#### Cervical Rib
*   A cervical rib is an anomalous extra rib attached to the seventh cervical vertebra (C7). It is present in about 0.5% of individuals. 
*   **Pathophysiology**: This rib (or a fibrous band connecting it to the first rib) can exert upward traction on the lower trunk of the brachial plexus (which arches over it).
*   **Clinical Presentation**: Patients may experience paraesthesia (abnormal tingling sensations) along the ulnar border of the forearm and wasting of the small muscles of the hand that are supplied by the T1 spinal segment.
*   Compression of the subclavian artery against the cervical rib can also lead to vascular changes, such as a diminished radial pulse or ischemic symptoms in the upper limb.

#### Thoracic Inlet Syndrome
*   The constellation of neurological and vascular symptoms caused by compression at the superior aperture of the thorax is often grouped under the term Thoracic Inlet Syndrome (clinically more broadly known as Thoracic Outlet Syndrome). This involves the compression of the T1 spinal nerve and the subclavian vessels as they exit the narrow space.

---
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
