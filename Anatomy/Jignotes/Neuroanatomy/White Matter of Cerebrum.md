---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 944
---
# White Matter of Cerebrum

The white matter of the cerebrum primarily consists of myelinated nerve fibers, neuroglial cells, and blood vessels. These fibers form the complex communication network of the central nervous system and are classified into three major groups based on their origin, course, and termination:

1. **Association fibers**
2. **Commissural fibers**
3. **Projection fibers**

> [!warning] Diagram Alert
> coronal section of the brain showing association commissural and projection fibers

---

### 1. Association Fibers

Association fibers interconnect different cortical areas within the _same_ cerebral hemisphere. They are critical for integrating information across different functional centers of one hemisphere.

**Classification of Association Fibers:**

- **Short Association Fibers (U-fibers):** These lie immediately deep to the cerebral cortex. They loop around the floor of sulci to connect adjacent gyri.
- **Long Association Fibers:** These form distinct bundles (fasciculi) that travel deeper in the white matter to connect distant lobes of the same hemisphere.

**Major Long Association Tracts**

| Fasciculus                           | Connections / Characteristics                                                                                                              |
| :----------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| **Superior longitudinal fasciculus** | The largest bundle. Connects the anterior part of the frontal lobe to the occipital and temporal lobes.                                    |
| **Inferior longitudinal fasciculus** | Runs anteriorly from the occipital lobe to the temporal lobe.                                                                              |
| **Uncinate fasciculus**              | Hook-shaped bundle connecting the motor speech area (Broca's) and orbital frontal cortex to the temporal pole.                             |
| **Cingulum**                         | Located within the cingulate gyrus; connects the frontal and parietal lobes to the parahippocampal and adjacent temporal cortical regions. |
| **Fronto-occipital fasciculus**      | Connects the frontal lobe to the occipital and temporal lobes, running deep to the superior longitudinal fasciculus.                       |

---

### 2. Commissural Fibers

Commissural fibers cross the midline to interconnect identical or corresponding functional areas of the two opposite cerebral hemispheres. They allow the right and left halves of the brain to share memory, learning, and coordinated actions.

**Types of Commissural Fibers:**

- **[[corpus callosum]]:** The largest and most prominent commissure. It is anatomically divided into four parts:
  - _Rostrum:_ Connects the orbital surfaces of the frontal lobes.
  - _Genu:_ The anterior bend. Fibers sweeping forward into the frontal lobes form the **forceps minor**.
  - _Body (Trunk):_ The main central part connecting the parietal and frontal lobes.
  - _Splenium:_ The posterior thick end. Fibers sweeping backward into the occipital lobes form the **forceps major**. Other fibers from the trunk and splenium form the _tapetum_, which roofs the posterior and inferior horns of the lateral ventricle.
- **Anterior Commissure:** Connects the archipallia (olfactory bulbs, piriform areas, and anterior parts of the temporal lobes) across the midline.
- **Posterior Commissure:** Connects the right and left superior colliculi. It transmits corticotectal fibers and crossing pupillary light reflex fibers (from the pretectal nucleus to the contralateral Edinger-Westphal nucleus).
- **Commissure of the Fornix (Hippocampal Commissure):** Connects the crura of the fornix, joining the hippocampal formations of both sides.
- **Habenular Commissure:** Connects the right and left habenular nuclei within the epithalamus.

> **Mnemonic for Commissural Fibers:**
> **A**ll **P**residents **H**ave **C**lassy **C**ars
>
> - **A**nterior commissure
> - **P**osterior commissure
> - **H**abenular commissure
> - **C**ommissure of the fornix
> - **C**orpus callosum

> **Mnemonic for parts of the Corpus Callosum (Anterior to Posterior):**
> **R**eal **G**eniuses **B**uy **S**ports-cars
>
> - **R**ostrum
> - **G**enu
> - **B**ody
> - **S**plenium

---

### 3. Projection Fibers

Projection fibers connect the cerebral cortex to lower subcortical centers (e.g., basal ganglia, diencephalon, brainstem, and spinal cord). They consist of both _afferent_ (ascending sensory) and _efferent_ (descending motor) fibers.

**Major Structures formed by Projection Fibers:**

- **Corona Radiata:** A fan-shaped, radiating distribution of white matter fibers emerging from and descending to the cerebral cortex. As these fibers descend, they converge to form the internal capsule.
- **[[internal capsule]]:** A compact, V-shaped band of projection fibers tightly packed between the basal nuclei and the thalamus. It is the most clinically vital white matter structure due to its dense concentration of motor and sensory tracts.
  - _Medial relations:_ Caudate nucleus and Thalamus.
  - _Lateral relation:_ Lentiform nucleus (Putamen and Globus Pallidus).

**Divisions of the Internal Capsule:**

| Part of Internal Capsule | Key Fibers Contained                                                                          |
| :----------------------- | :-------------------------------------------------------------------------------------------- |
| **Anterior limb**        | Frontopontine fibers, Anterior thalamic radiation                                             |
| **Genu**                 | Corticonuclear (corticobulbar) fibers                                                         |
| **Posterior limb**       | Corticospinal fibers (upper and lower limb), Superior thalamic radiation (general sensations) |
| **Sublentiform part**    | Auditory radiation, Temporopontine fibers                                                     |
| **Retrolentiform part**  | Optic radiation, Parietopontine and Occipitopontine fibers                                    |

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
