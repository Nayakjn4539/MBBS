---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 950
---
# Insula

The **insula** is a distinct, hidden lobe of the cerebral hemisphere that lies deeply sunken within the depths of the lateral sulcus (Sylvian fissure). It is concealed from the superolateral surface of the brain by the overhanging opercula (lips) of the frontal, parietal, and temporal lobes.

### Location and Surface Landmarks
*   **Deep to the Pterion:** The insula lies deep to the pterion, an important surface landmark and meeting point of four bones (frontal, parietal, squamous temporal, and greater wing of sphenoid).
*   **Lateral Sulcus:** It forms the floor of the lateral sulcus. To physically expose the insula during dissection, the temporal lobe must be depressed and the frontal and parietal opercula must be retracted or cut away.

> [!warning] Diagram Alert
> lateral view of the cerebral hemisphere with the frontal parietal and temporal opercula retracted to expose the insula within the lateral sulcus

### Deep Anatomical Relations (Superficial to Deep)
Understanding the structures immediately deep to the insula is a high-yield exam topic, especially when viewed in coronal or horizontal sections of the brain. Moving strictly from the lateral cortical surface of the insula medially towards the diencephalon, the structures are arranged in highly specific layers.

| Layer | Structure | Description |
| :--- | :--- | :--- |
| **1** | **Insular Cortex** | The grey matter forming the surface of the insula. |
| **2** | **Extreme Capsule** | A thin layer of white matter separating the insular cortex from the claustrum. |
| **3** | **Claustrum** | A thin, saucer-shaped layer of grey matter situated deep to the white matter of the insula. |
| **4** | **External Capsule** | A layer of white matter separating the claustrum from the lentiform nucleus. |
| **5** | **[[Lentiform nucleus]]** | A wedge-shaped mass of basal ganglia grey matter consisting of the outer *putamen* and the inner *globus pallidus*. |
| **6** | **Internal Capsule** | A prominent, V-shaped band of projection white matter fibers carrying major ascending and descending tracts. |
| **7** | **Caudate Nucleus & Thalamus** | The deepest grey matter structures bordering the lateral and third ventricles. |

> [!warning] Diagram Alert
> horizontal section of the brain demonstrating the layers from the insular cortex medially through the extreme capsule claustrum external capsule lentiform nucleus internal capsule and thalamus

***Mnemonic to remember the layers from lateral to medial:***
**I** **E**at **C**heese, **E**ggs, **L**ettuce, **I**ce-cream & **T**oast
*   **I**nsula
*   **E**xtreme capsule
*   **C**laustrum
*   **E**xternal capsule
*   **L**entiform nucleus (Putamen & Globus pallidus)
*   **I**nternal capsule
*   **T**halamus / Caudate

### Clinical Anatomy
*   **Pterion Fractures:** Because the insula lies deep to the pterion, severe lateral skull trauma can lead to fractures at this site. The **anterior division of the middle meningeal artery** runs just deep to the pterion. Rupture of this vessel results in an **extradural (epidural) hemorrhage**. 
*   **Mass Effect:** An expanding extradural hematoma in this region will compress the insula and the adjacent motor speech areas (Broca's area, which lies just superficial to the insula on the dominant hemisphere) and motor cortex, potentially leading to contralateral hemiplegia and aphasia.

### Key Surrounding Structures
When exploring the region surrounding the insula, several key neurovascular and structural relationships must be noted:
1.  **Middle Cerebral Vessels:** The branches of the middle cerebral artery course directly over the surface of the insula within the lateral sulcus before exiting to supply the superolateral surface of the cerebral hemisphere.
2.  **Broca's Area:** In the dominant hemisphere (typically the left), the motor speech area of Broca is situated in the inferior frontal gyrus, immediately superficial and anterior to the insula.
3.  **Sylvian Fissure (Lateral Sulcus):** The main stem of this fissure acts as the anatomical doorway to the insula.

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
