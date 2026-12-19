---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1006
---
# Carotid System

### Carotid System: Neuroanatomy and Brain Blood Supply

The [[Internal Carotid Artery]] (ICA) and its branches form the anterior circulation of the brain, supplying the majority of the forebrain, including the cerebral cortex, basal nuclei, and diencephalon. 

#### Origin and General Course
The internal carotid artery originates at the bifurcation of the common carotid artery in the neck. At its origin, it presents a localized dilation known as the carotid sinus, which functions as a baroreceptor. The artery ascends vertically in the neck within the carotid sheath and enters the cranial cavity by passing through the carotid canal of the temporal bone. 

#### Segments of the Internal Carotid Artery
The course of the ICA is classically divided into four distinct anatomical segments:

| Segment | Anatomical Path | Key Features & Branches |
| :--- | :--- | :--- |
| **Cervical Part** | Ascends in the neck within the carotid sheath | Gives **no branches** in the neck. |
| **Petrous Part** | Traverses the carotid canal within the petrous portion of the temporal bone | Gives off tiny branches like the artery of the pterygoid canal. |
| **Cavernous Part** | Runs horizontally forward through the [[Cavernous Sinus]] | Accompanied by the abducent nerve; gives branches to the trigeminal ganglion and pituitary gland. |
| **Cerebral Part** (Supraclinoid) | Emerges medial to the anterior clinoid process, pierces the dura and arachnoid mater, and enters the subarachnoid space | Divides into terminal branches at the medial end of the lateral cerebral sulcus. |

#### Major Branches of the Cerebral Portion
Once the ICA enters the subarachnoid space, it gives off five critical branches before terminating. 

*Mnemonic to remember the cerebral branches of the ICA:* **O**prah **P**refers **A**ll **A**merican **M**oney.
1. **O**phthalmic Artery: Enters the orbit through the optic canal alongside the optic nerve to supply the eye and orbital structures.
2. **P**osterior Communicating Artery: Runs posteriorly to join the posterior cerebral artery (a branch of the basilar artery), forming a vital link between the anterior and posterior circulations.
3. **A**nterior Choroidal Artery: A slender branch that supplies the choroid plexus of the lateral ventricle, optic tract, and parts of the internal capsule and basal ganglia.
4. **A**nterior Cerebral Artery (ACA): One of the two terminal branches. It runs superiorly over the optic nerve and follows the longitudinal curve of the corpus callosum. 
5. **M**iddle Cerebral Artery (MCA): The larger of the two terminal branches. It courses laterally directly into the lateral sulcus of the brain.

#### Cortical and Central Distribution

**Anterior Cerebral Artery (ACA)**
*   *Cortical Supply*: Supplies the medial surface of the cerebral hemisphere, sweeping back over the corpus callosum. It provides blood to the orbital, frontal, and parietal cortical regions on the medial aspect.
*   *Central Branches*: Gives rise to the medial striate artery, which penetrates the anterior perforated substance to supply the anterior part of the head of the caudate nucleus, putamen, and internal capsule.

**Middle Cerebral Artery (MCA)**
*   *Cortical Supply*: Exits the lateral sulcus to supply the vast majority of the superolateral surface of the cerebral hemisphere, encompassing major motor and sensory areas of the frontal, parietal, and temporal lobes.
*   *Central Branches*: Gives off the crucial lateral striate (lenticulostriate) arteries. These vessels ascend to supply the lentiform nucleus, caudate nucleus, and the posterior limb of the internal capsule.

#### The [[Circle of Willis]] (Circulus Arteriosus)
The internal carotid system contributes to the anterior half of the Circle of Willis, a hexagonal arterial anastomosis located at the base of the brain in the interpeduncular fossa. 
*   **Formation**: It is formed by the anterior cerebral arteries (linked by the anterior communicating artery), the internal carotid arteries, the posterior communicating arteries, and the posterior cerebral arteries (terminal branches of the basilar artery).
*   **Function**: This ring provides critical collateral circulation. If one major vessel is gradually occluded, blood flow from the other arteries can cross the communicating channels to maintain cerebral perfusion.

> [!warning] Diagram Alert
> Anatomy of the Internal Carotid Artery and the Circle of Willis at the base of the brain

#### Clinical Anatomy
*   **Stroke and Hemiplegia**: Occlusion or rupture of the MCA or its lateral striate branches affects the internal capsule, disrupting the corticospinal tracts. This leads to classic upper motor neuron contralateral hemiplegia. The largest of these lateral striate vessels is clinically termed *Charcot’s artery of cerebral hemorrhage*.
*   **Aneurysms**: Berry aneurysms frequently form at the bifurcation points of the internal carotid branches within the Circle of Willis (e.g., at the junction of the ICA and posterior communicating artery). Rupture of these aneurysms leads to a life-threatening subarachnoid hemorrhage, presenting with a sudden "thunderclap" headache.
*   **Cavernous Sinus Thrombosis**: Because the ICA runs directly *through* the cavernous sinus, infections spreading from the face can cause cavernous sinus thrombosis, compressing the ICA and adjacent cranial nerves (III, IV, V1, V2, VI).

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
