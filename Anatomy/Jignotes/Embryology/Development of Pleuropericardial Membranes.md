---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 238
---

# Development of Pleuropericardial Membranes

### Overview of Pleuropericardial Membranes
The pleuropericardial membranes are crucial embryological structures that develop to partition the primitive [[intraembryonic coelom]] into separate cavities. Specifically, they form the physical barrier that separates the definitive [[pericardial cavity]] (housing the [[heart]]) from the paired pleural cavities (housing the lungs). 

### Embryological Origin and Initial Formation
The development of the pleuropericardial membranes occurs synchronously with the growth of the lung buds and the vascular system in the early embryo.

1. **Formation of the Pulmonary Ridge:** The process begins within the pericardioperitoneal canals, which are narrow conduits connecting the primitive pericardial cavity and peritoneal cavity. 
2. **Vascular Influence:** The growth and ventral movement of the common cardinal veins create a curved elevation of tissue on the lateral wall of each pericardioperitoneal canal. This elevation is known as the pulmonary ridge.
3. **Connection to Septum Transversum:** The pulmonary ridge is continuous with the dorsolateral edge of the septum transversum. 
4. **Divergence into Two Membranes:** As the expanding lung buds abut this ridge and grow caudally, the pulmonary ridge hollows out and divides into two diverging membranes:
   * A cranial fold called the **pleuropericardial membrane** (or pericardiopleural fold), located above the developing lung bud.
   * A caudal fold called the **pleuroperitoneal membrane**, located below the lung bud.

### Contents of the Pleuropericardial Membranes
During their development, the pleuropericardial membranes encase vital neurovascular structures passing through the region.
* **common cardinal vein**: The major venous drainage channel of the early embryo.
* **[[phrenic nerve]]**: Elongates and courses through this membrane to eventually reach the septum transversum (future thoracoabdominal diaphragm).

> [!warning] Diagram Alert
> cross section of embryo showing expanding lung buds splitting the body wall mesenchyme to form the pleuropericardial membrane containing the phrenic nerve and common cardinal vein

### Expansion of Pleural Cavities and Splitting of the Body Wall
The true definitive form of the pleuropericardial membranes is largely dictated by the massive expansion of the lungs.

* **Excavation of Mesenchyme:** The lung buds grow rapidly, ballooning the pericardioperitoneal canals into larger pleural cavities.
* **Splitting the Body Wall:** As the pleural cavities expand ventromedially and dorsolaterally, they excavate into the somatopleuric mesenchyme of the body wall. 
* **Formation of the Definitive Membrane:** This massive expansion physically splits the body wall mesoderm into two parts:
  1. An *outer part* that forms the definitive [[thoracic wall]].
  2. An *inner part* that forms the definitive **pleuropericardial membrane** covering the pericardial cavity.
* **Medial Shift:** Because of the lungs' lateral expansion, the common cardinal vein and the phrenic nerve (trapped within the membrane) are pushed from a lateral position to lie medially within the [[mediastinum]].

### Closure of the Pericardiopleural Opening
The initial communication between the pleural cavity and the pericardial cavity (the pericardiopleural opening) must be sealed to isolate the heart.

1. **Narrowing of the Slit:** The opening, which lies medial to the common cardinal vein, gradually narrows to a slit.
2. **Mechanism of Closure:** The closure is *not* primarily achieved by the active growth of the pleuropericardial membrane itself. Instead, it is obliterated by the rapid growth, apposition, and expansion of the surrounding viscera, particularly the heart, great vessels, lungs, [[trachea]], and esophagus.
3. **Asymmetry in Closure:** The right common cardinal vein is significantly larger than the left due to venous shunting in the embryo. Because of this, the right opening closes earlier than the left. Consequently, developmental failures of closure are almost always found on the left side.

### Adult Derivatives of the Pleuropericardial Membranes
Once fully fused and matured, the pleuropericardial membranes (which are of somatopleuric origin) differentiate into critical layers of the adult thoracic cavity.

* **[[fibrous pericardium]]**: The tough, outer connective tissue sac enclosing the heart.
* **parietal serous pericardium**: The slick, serous lining on the deep surface of the fibrous pericardium.
* **mediastinal parietal pleura**: The pleural layer directly covering the lateral aspect of the mediastinum.

### Summary Tables

| Embryological Structure | Origin / Contributes From | Key Events |
| :--- | :--- | :--- |
| **pulmonary ridge** | Lateral wall of pericardioperitoneal canals | Divides into cranial (pleuropericardial membrane) and caudal (pleuroperitoneal membrane) folds. |
| **pleuropericardial membrane** | somatopleuric mesenchyme of body wall | Splits from the thoracic wall due to expanding pleural cavities. |

| Contents of the Membrane | Adult Destination / Fate |
| :--- | :--- |
| **common cardinal vein** | Contributes to the [[superior vena cava]] (right side) and [[coronary sinus]] (left side). |
| **phrenic nerve** | Runs medially through the mediastinum on the surface of the fibrous pericardium to innervate the diaphragm. |

| Adult Derivative | Embryological Origin |
| :--- | :--- |
| **fibrous pericardium** | pleuropericardial membrane |
| **parietal serous pericardium** | pleuropericardial membrane |
| **mediastinal parietal pleura** | pleuropericardial membrane |

### Mnemonic
To remember the contents trapped within the Pleuropericardial membrane, remember that it guards the **"PC"**:
* **P** = **phrenic nerve**
* **C** = **common cardinal vein**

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
