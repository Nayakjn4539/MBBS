---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1250
---

# Decorticate Rigidity

Decorticate rigidity (also known as decorticate posturing) is a severe and abnormal postural reflex characterized by specific flexion and extension patterns of the extremities. It indicates profound damage to the [[central nervous system]], particularly involving lesions that isolate the forebrain from the lower brainstem structures.

> [!warning] Diagram Alert
> Schematic diagram illustrating a mid-sagittal view of the brainstem and spinal cord showing a transection level rostral to the superior colliculus and the intact descending tracts causing decorticate posturing

#### Clinical Presentation
Patients exhibiting decorticate rigidity present with a highly stereotyped posture due to the unopposed action of specific descending motor pathways. 

| Body Region | Postural Response |
| :--- | :--- |
| **Upper Limbs** | Flexion of the arms, wrists, and fingers. |
| **Fingers & Forearms** | Strongly pronated. |
| **Lower Limbs** | Extension of the legs. |
| **Feet** | Inward pointed toes (plantar flexion). |
| **Head & Neck** | Extended. |

#### Site of Lesion
* The structural damage or functional transection occurs **rostral to the superior colliculus**.
* This effectively isolates the cerebral cortex from the brainstem.
* Because the lesion is positioned above the midbrain, the red nucleus and its descending motor projections remain intact.

#### Pathophysiologic Mechanism
The distinct flexor-extensor posture is a direct result of the specific neural tracts that are either damaged or spared by the lesion:
* **Interrupted Pathways:** The corticospinal fibers and corticobulbar fibers are severed or functionally compromised, removing upper cortical inhibition and voluntary motor control.
* **Intact Flexor Pathways:** The red nucleus, located in the midbrain, remains completely intact. It sends signals via the [[rubrospinal tract]] (or rubrospinal fibers), which primarily facilitates flexor motor neurons in the upper extremities, overriding extensor tone in the arms.
* **Intact Extensor Pathways:** The vestibular nuclei and reticular formation in the lower brainstem remain intact and continue to send excitatory signals via the vestibulospinal fibers and reticulospinal fibers. Without cortical modulation, these tracts cause intense excitation of extensor motor neurons, predominantly affecting the lower extremities and axial musculature.

#### Clinical Context and Progression
* **Etiology:** Typically arises from space-occupying lesions such as large tumors, hemorrhages, strokes, or [[abscesses]] located in the cerebral hemisphere.
* **Progression via Herniation:** If the supratentorial mass enlarges, it can cause an uncal herniation (compression of the uncus of the temporal lobe over the cerebellar tentorium) or a central herniation (downward compression of the thalamic reticular formation).
* **Worsening of Condition:** If the brain herniation progresses downwards to compress the midbrain, the red nucleus becomes compromised. At this point, the patient's posture will transition from decorticate rigidity to [[decerebrate rigidity]] (characterized by extension of *all* four limbs). This transition signifies a severe deterioration of the patient's neurological status and an impending loss of vital medullary functions.

> **Mnemonic:** 
> To remember the arm posture in this condition:
> In de-**COR**-ticate posturing, the arms are flexed and brought tightly inward toward the **CORE** (chest).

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
