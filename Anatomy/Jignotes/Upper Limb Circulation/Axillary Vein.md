---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 334
---

# Axillary Vein

### Origin and Formation
The axillary vein is a major deep vein of the upper limb responsible for draining venous blood from the arm, [[axilla]], and upper chest wall. 
* **Continuation:** It begins as the direct upward continuation of the [[basilic vein]].
* **Formation Point:** It is joined by the venae comitantes of the [[brachial artery]] slightly above the lower border of the teres major muscle.

### Course and Termination
* **Course:** It travels upwards through the axilla, lying primarily on the medial side of the [[axillary artery]]. 
* **Termination:** It ends at the outer border of the [[first rib]], where it continues directly as the [[subclavian vein]].

> [!warning] Diagram Alert
> Flowchart illustrating the formation of the axillary vein from the basilic vein, its course through the axilla alongside the axillary artery, and its continuation as the subclavian vein at the first rib.

### Anatomical Relations
Within the axilla, the axillary vein is intimately related to the axillary artery, the brachial plexus, and regional [[lymph nodes]]. Its exact relations change as it ascends.

| Aspect | Anatomical Structures in Relation to the Axillary Vein |
| :--- | :--- |
| **Lateral** | The axillary artery lies immediately lateral to the vein throughout its course. |
| **Intervening Structures (Between Artery and Vein)** | Medial cord of the brachial plexus, medial pectoral nerve, medial cutaneous nerve of the forearm, and [[ulnar nerve]]. |
| **Medial** | Medial cutaneous nerve of the arm and the apical group of axillary lymph nodes. |

### Tributaries
The axillary vein receives multiple tributaries that broadly correspond to the arterial branches of the axillary artery, with a few notable exceptions. 

* **Direct Tributaries:**
  1. Subscapular vein
  2. Lateral thoracic vein 
  3. Posterior circumflex humeral vein
  4. Anterior circumflex humeral vein
  5. Superior thoracic vein
  6. **[[Cephalic vein]]:** Pierces the [[clavipectoral fascia]] to drain directly into the upper part of the axillary vein.
* **Exceptions:** The veins accompanying the branches of the thoracoacromial artery do *not* drain directly into the axillary vein. Instead, they empty into the cephalic vein before it joins the axillary system. 

*Mnemonic for Tributaries corresponding to the Axillary Artery:* **S**ave **T**he **L**ions **S**ome **A**natomy **P**arts (Superior thoracic vein, Thoracoacromial vein (indirectly via cephalic), Lateral thoracic vein, Subscapular vein, Anterior circumflex humeral vein, Posterior circumflex humeral vein).

### Clinical Anatomy
* **Surgical Resection in Breast Cancer:** In radical surgeries for carcinoma of the breast (such as mastectomy with axillary lymph node dissection), the axillary lymph nodes must be cleared. Sometimes, a segment of the axillary vein is infiltrated by malignant growths and must be resected. 
* **Collateral Venous Drainage:** If the axillary vein is blocked or ligated, a small communicating channel between the cephalic vein and the external jugular vein (crossing anterior to the [[clavicle]]) can massively enlarge to maintain venous return from the upper limb. Disruption of this collateral during [[clavicle fracture]] can lead to a large [[haematoma]].
* **Role in Superior Vena Cava Obstruction:** In cases of superior vena cava obstruction, the lateral thoracic vein acts as a crucial collateral bypass. Blood reverses flow through the thoracoepigastric vein into the lateral thoracic vein, then to the axillary vein, and eventually back to the heart, bypassing the blockage.
* **Venous Puncture and Central Lines:** Due to its large size and predictable medial relation to the axillary artery, the axillary vein is often a site for the placement of central venous catheters or pacemaker leads. Care must be taken not to puncture the adjacent axillary artery or elements of the brachial plexus.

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
