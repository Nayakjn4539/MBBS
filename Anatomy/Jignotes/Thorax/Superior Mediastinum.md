---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 454
---

# Superior Mediastinum

The superior mediastinum is the upper subdivision of the [[mediastinum]], occupying the space between the two pleural sacs in the upper thoracic cavity. It acts as a critical transit zone for structures passing between the neck, thorax, and upper limbs. 

> [!warning] Diagram Alert
> Boundaries and subdivisions of the mediastinum showing the superior mediastinum and the transverse thoracic plane

#### Boundaries
The anatomical boundaries that define the superior mediastinum are:
*   **Anteriorly:** Posterior surface of the manubrium sterni.
*   **Posteriorly:** Anterior surfaces of the upper four [[thoracic vertebrae]] (T1 vertebra to T4 vertebra) and their intervening intervertebral discs.
*   **Superiorly:** The plane of the [[thoracic inlet]] (superior thoracic aperture).
*   **Inferiorly:** An imaginary horizontal plane (the transverse thoracic plane) passing from the sternal angle (angle of Louis) anteriorly to the lower border of the body of the T4 vertebra posteriorly.
*   **Laterally (On each side):** Right and left mediastinal pleurae.

---

#### Contents of the Superior Mediastinum
The superior mediastinum contains a dense concentration of vital viscera, vessels, and nerves. The structures are tightly "shrink-wrapped" laterally by the mediastinal pleurae.

| Category | Structures Included |
| :--- | :--- |
| **Arteries** | • [[Arch of aorta]]<br>• Brachiocephalic trunk<br>• Left common carotid artery<br>• Left subclavian artery |
| **Veins** | • Upper half of the [[superior vena cava]]<br>• Right and left brachiocephalic veins<br>• Left superior intercostal vein<br>• Terminal part of the [[azygos vein]] |
| **Nerves** | • Right and left vagus nerves<br>• Right and left phrenic nerves<br>• Left recurrent laryngeal nerve<br>• Cardiac nerves (contributing to the [[superficial cardiac plexus]] and [[deep cardiac plexus]])<br>• Thoracic sympathetic trunks |
| **Viscera / Tubes** | • [[Trachea]]<br>• Esophagus |
| **Lymphatic Structures** | • [[Thymus]] (or fibrofatty remnants in adults)<br>• [[Thoracic duct]]<br>• [[Tracheobronchial lymph nodes]], paratracheal lymph nodes, and prevascular lymph nodes |
| **Muscles** | • Origins of the sternohyoid muscle and sternothyroid muscle<br>• Inferior portions of the longus colli muscle |

> [!warning] Diagram Alert
> Cross section of the superior mediastinum at the level of T3 or T4 showing the arrangement of structures from anterior to posterior

#### Structural Arrangement (Anterior to Posterior)
Understanding the anteroposterior arrangement of structures is crucial for radiological imaging and surgery:
1.  **Most Anterior:** Thymus / thymic remnants.
2.  **Venous Plane:** Left brachiocephalic vein, right brachiocephalic vein, and the upper portion of the superior vena cava. *(Note: Large veins are predominantly situated on the right side).*
3.  **Arterial Plane:** Arch of aorta and its three major branches.
4.  **Airway:** Trachea (with the left recurrent laryngeal nerve located in the left tracheoesophageal groove).
5.  **Digestive Tract:** Esophagus.
6.  **Most Posterior:** Thoracic duct (lying to the left of the esophagus) and the sympathetic trunks against the vertebral column.

---

#### Easy Mnemonics for Contents

To remember the major contents of the superior mediastinum, use the following mnemonics:

**Mnemonic 1: BATS AND TENT**
*   **B** - Brachiocephalic veins
*   **A** - Arch of aorta
*   **T** - Thymus
*   **S** - Superior vena cava
*   **AND**
*   **T** - Trachea
*   **E** - Esophagus
*   **N** - Nerves (Vagus nerves & Phrenic nerves)
*   **T** - Thoracic duct

**Mnemonic 2: PVT Left BATTLE**
*   **P** - [[Phrenic nerve]]
*   **V** - [[Vagus nerve]]
*   **T** - Thoracic duct
*   **Left** - Left recurrent laryngeal nerve (Not the right!)
*   **B** - Brachiocephalic veins
*   **A** - Aortic arch (and its 3 branches)
*   **T** - Thymus
*   **T** - Trachea
*   **L** - [[Lymph nodes]]
*   **E** - Esophagus

---

#### Clinical Anatomy & Applied Aspects

**1. Mediastinal Syndrome**
There is very little loose connective tissue between the mobile organs of the mediastinum. Consequently, the space is unyielding, and any expanding mass (e.g., bronchogenic carcinoma, Hodgkin’s disease causing enlarged mediastinal lymph nodes, or aortic aneurysm) compresses adjacent structures, leading to a cluster of symptoms known as mediastinal syndrome:
*   **Compression of the superior vena cava:** Leads to severe engorgement of veins in the upper half of the body, facial edema, and cyanosis (Superior Vena Cava Syndrome).
*   **Compression of the trachea:** Results in dyspnea (difficulty breathing) and a harsh, brassy cough.
*   **Compression of the esophagus:** Causes [[dysphagia]] (difficulty swallowing).
*   **Compression of the left recurrent laryngeal nerve:** Produces unilateral vocal cord paralysis, manifesting as dysphonia (hoarseness of voice).
*   **Compression of the phrenic nerve:** Causes ipsilateral paralysis (elevation) of the hemidiaphragm.
*   **Compression of the intercostal nerves:** Results in referred pain over the thoracic wall known as intercostal neuralgia.

**2. The Right-Sided "Dead Space"**
In the superior mediastinum, major veins are located on the right side, while major arteries are on the left. During periods of increased cardiac output, the thin-walled veins expand enormously, while the thick-walled arteries do not. This creates a functional "dead space" on the right side. Tumors, pathological fluids, and expanding masses tend to project into this right-sided space due to the lower resistance compared to the rigid arterial side.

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
