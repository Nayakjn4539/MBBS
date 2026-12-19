---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 467
---

# Descending Aorta

### Descending Thoracic Aorta

The descending thoracic aorta is the continuation of the arch of the aorta and represents the longest segment of the [[thoracic aorta]]. It serves as the primary arterial trunk supplying oxygenated blood to the posterior [[thoracic wall]], the [[spinal cord]], and the viscera within the [[posterior mediastinum]].

#### Extent and Course
*   **Beginning:** It originates on the left side of the lower border of the body of the fourth thoracic vertebra (T4), which corresponds approximately to the level of the sternal angle. 
*   **Course:** It descends within the posterior mediastinum. Initially located to the left of the vertebral column, it descends with an inclination to the right to reach the midline anterior to the vertebral bodies.
*   **Termination:** It terminates at the lower border of the twelfth thoracic vertebra (T12) by passing through the aortic opening of the respiratory diaphragm. Beyond this point, it continues as the [[abdominal aorta]].

> [!warning] Diagram Alert
> A schematic sagittal view of the posterior mediastinum showing the course of the descending thoracic aorta, its transition through the diaphragm, and its major anterior and posterior relations

#### Topographical Relations
The descending thoracic aorta has critical relationships with major structures of the [[mediastinum]]. 

| Aspect | Anatomical Relations |
| :--- | :--- |
| **Anterior** | From superior to inferior: Root of left lung, [[pericardium]] and [[heart]] (which separate it from the [[left atrium]]), [[oesophagus]], and the lumbar part of the respiratory diaphragm. |
| **Posterior** | The bodies of the lower eight [[thoracic vertebrae]] (T5-T12) and their intervening intervertebral discs. The [[accessory hemiazygos vein]] (superiorly) and the [[hemiazygos vein]] (inferiorly). |
| **Right Side** | The [[thoracic duct]] and the [[azygos vein]]. |
| **Left Side** | The mediastinal pleura and the [[left lung]]. |

***Special Note on Oesophageal Relations:***
The oesophagus and the [[oesophageal plexus]] of nerves maintain a very close, spiral relationship with the descending thoracic aorta. In the upper thorax, the oesophagus lies to the right of the aorta; in the lower thorax, it moves anterior to the aorta; and at the level of the respiratory diaphragm, it lies anterolaterally to the left. 

#### Branches of the Descending Thoracic Aorta
The branches can be broadly classified into visceral branches (supplying thoracic organs) and parietal branches (supplying the thoracic wall and diaphragm). 

> **Mnemonic to remember the branches:**
> **B**ig **P**enguins **S**ometimes **O**bserve **M**any **P**olar **S**eas
> (*Bronchial, Pericardial, Superior phrenic, Oesophageal, Mediastinal, Posterior intercostal, Subcostal*)

| Branch Type | Name of the Artery | Origin and Distribution |
| :--- | :--- | :--- |
| **Visceral** | **Left [[bronchial arteries]]** | Usually two in number, arising directly from the aorta (the upper opposite T5, the lower just below the left bronchus). They supply the [[bronchial tree]]. |
| **Visceral** | **Oesophageal branches** | 2 to 3 branches supplying the middle third of the oesophagus. |
| **Visceral** | **Pericardial branches** | Small vessels running to supply the [[fibrous pericardium]] and the parietal layer of the [[serous pericardium]]. |
| **Visceral** | **Mediastinal branches** | Supply the [[lymph nodes]] and adipose tissue within the posterior mediastinum. |
| **Parietal** | **[[Posterior intercostal arteries]]** | Nine pairs (3rd to 11th) supplying the lower nine intercostal spaces. *Note: Right branches are longer than the left as they must cross the vertebral bodies*. |
| **Parietal** | **Subcostal arteries** | The lowest paired branches supplying the region below the 12th rib. |
| **Parietal** | **Superior phrenic arteries** | Two branches ending on the superior surface of the [[diaphragm]], anastomosing with the musculophrenic and pericardiacophrenic arteries. |

*Note on Variations:* A small aberrant artery (a vestige of the right dorsal aorta) may occasionally arise from the right side of the descending aorta near the origin of the right bronchial artery, ascending behind the trachea and oesophagus.

#### Surface Marking
The projection of the descending thoracic aorta on the anterior body wall is marked by two parallel lines drawn 2.5 cm apart. 
1. **Beginning:** Starts at the sternal end of the left second costal cartilage.
2. **Course:** Passes downwards and medially.
3. **Termination:** Ends in the median plane roughly 2.5 cm above the [[transpyloric plane]].

#### Clinical Anatomy

**1. Aortic Aneurysm**
Descending aortic aneurysms are primarily caused by [[atherosclerosis]] (accounting for up to 90% of cases), though they can also result from mycotic disease or direct trauma. These localized dilations can compress surrounding mediastinal structures, potentially leading to [[dysphagia]] (from oesophageal compression) or dyspnoea.

**2. [[Aortic Dissection]]**
A condition where a tear in the tunica intima allows blood to surge into the tunica media, creating a false lumen (a "double-barrel" aorta). 
*   **Classification:** Dissections involving the descending thoracic aorta distal to the left subclavian artery are classified as *Stanford Type B* or *DeBakey Type III* (IIIa if ending above the diaphragm, IIIb if extending below).
*   **Complications:** As the dissection advances, it can occlude the posterior intercostal arteries. Because these vessels give rise to the radicular arteries supplying the spinal cord and nerves, their blockage can lead to severe "girdle" pain (e.g., across a specific dermatome) and potentially spastic paralysis due to spinal cord ischemia. Type B dissections can typically be managed medically, unlike ascending dissections which require emergent surgery.

**3. Aortic Rupture in Trauma**
Blunt force trauma, typically from high-speed motor vehicle accidents, can cause a tear involving the tunica intima and tunica media. A common site for such traumatic rupture is the aortic isthmus region (distal to the left subclavian artery), representing the transition point between the mobile aortic arch and the relatively fixed descending thoracic aorta. Ruptures here have a high immediate mortality rate due to rapid exsanguination or cardiac tamponade if contained retrogradely.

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
