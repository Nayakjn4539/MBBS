---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 983
---
# Cerebellum

### External Features

The cerebellum is the largest part of the hindbrain and is situated in the posterior cranial fossa, located beneath the tentorium cerebelli and posterior to the pons and medulla oblongata.

- **Hemispheres and Vermis:** It consists of two large Cerebellar hemisphere masses united by a narrow median structure called the vermis.
- **Surfaces:**
  - _Superior surface:_ Slightly convex, where the two hemispheres are continuous with each other.
  - _Inferior surface:_ Displays a deep median notch called the vallecula, which physically separates the right and left hemispheres.
- **Notches:** The anterior aspect has a wide, deep notch lodging the pons and medulla, while the posterior aspect has a narrow, deep notch that houses the falx cerebelli.
- **Peduncles:** The cerebellum is firmly connected to the brainstem by three bilaterally paired bundles of nerve fibers known as the superior, middle, and inferior cerebellar peduncles.

### Anatomical Subdivisions

The cerebellum is divided into numerous lobules and three primary lobes by deeply penetrating fissures.

- **Primary fissure:** A distinct V-shaped fissure on the superior surface that separates the anterior lobe from the middle (posterior) lobe.
- **Horizontal fissure:** An extensive fissure that separates the superior and inferior surfaces of the cerebellum.
- **Uvulonodular (posterolateral) fissure:** Situated on the inferior surface, this fissure separates the nodule from the uvula, demarcating the flocculonodular lobe from the posterior lobe.

> [!warning] Diagram Alert
> Anatomical and morphological subdivisions of the cerebellum showing the primary horizontal and uvulonodular fissures

### Morphological and Functional Subdivisions

Based on phylogenetic development and function, the cerebellum is divided into three distinct zones.

| Morphological Division                    | Anatomical Parts Included                                                  | Primary Functions                                                                                 |
| :---------------------------------------- | :------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------ |
| **Archicerebellum (Vestibulocerebellum)** | Flocculonodular lobe and the lingula                                       | Maintains balance, equilibrium, and controls eyeball movements.                                   |
| **Paleocerebellum (Spinocerebellum)**     | Anterior lobe (excluding lingula) plus the pyramid and uvula of the vermis | Regulates muscle tone and coordinates synergistic activity of agonistic and antagonistic muscles. |
| **Neocerebellum (Pontocerebellum)**       | Middle (posterior) lobe (excluding the pyramid and uvula)                  | Planning and programming of fine, rapid, and purposeful voluntary movements.                      |

### Internal Structure

The cerebellum exhibits a uniform (homotypical) structure throughout, comprising an outer cortex of gray matter and an inner core of white matter. The highly branched, tree-like arrangement of the white matter projecting into the gray matter is termed the Arbor vitae.

#### Cerebellar Cortex (Gray Matter)

The cortex is organized into three distinct layers:

1.  **Molecular layer (Outer):** Appears lighter on H&E staining and contains numerous nerve fibers, stellate cells, basket cells, and neuroglia.
2.  **Purkinje cell layer (Middle):** Consists of a single row of large, flask-shaped Purkinje cells. These are the sole output neurons of the cerebellar cortex and exert an inhibitory influence on the deep cerebellar nuclei.
3.  **Granular layer (Inner):** Stains darkly due to densely packed, small granule cells (which are excitatory) and larger Golgi cells (inhibitory). Mossy fibers synapse here to form cerebellar glomeruli.

#### Intracerebellar Nuclei

Four pairs of [[Deep cerebellar nuclei]] are embedded deep within the central white matter. From lateral to medial, they are:

- **D**entate nucleus (largest, neocerebellar).
- **E**mboliform nucleus (paleocerebellar).
- **G**lobose nucleus (paleocerebellar).
- **F**astigial nucleus (archicerebellar).

_Mnemonic to remember the deep cerebellar nuclei from lateral to medial:_ **D**octor **E**at **G**ood **F**ood.

### Connections of the Cerebellum

The cerebellum integrates widespread afferent inputs and modulates motor activity via efferent pathways traveling through the cerebellar peduncles.

| Cerebellar Peduncle              | Brainstem Connection | Major Afferent Tracts                                                            | Major Efferent Tracts                        |
| :------------------------------- | :------------------- | :------------------------------------------------------------------------------- | :------------------------------------------- |
| **Superior Cerebellar Peduncle** | Midbrain             | Anterior spinocerebellar, Tectocerebellar                                        | Dentatothalamic, Dentatorubral (globorubral) |
| **Middle Cerebellar Peduncle**   | Pons                 | Pontocerebellar                                                                  | None (chiefly afferent)                      |
| **Inferior Cerebellar Peduncle** | Medulla Oblongata    | Posterior spinocerebellar, Cuneocerebellar, Olivocerebellar, Vestibulocerebellar | Cerebellovestibular, Cerebello-olivary       |

### Blood Supply

The cerebellum receives a rich arterial supply from three pairs of arteries:

- **Superior cerebellar artery:** A branch of the basilar artery.
- **Anterior inferior cerebellar artery:** A branch of the basilar artery.
- **Posterior inferior cerebellar artery:** A branch of the vertebral artery.

### Clinical Anatomy

Unlike the cerebrum, each cerebellar hemisphere controls voluntary movements and muscle tone on the ipsilateral (same) side of the body. Cerebellar lesions do not cause paralysis but result in severe uncoordination of voluntary movement. Clinical signs of cerebellar dysfunction include:

- **Hypotonia:** Loss of normal muscle resistance and tone.
- **Ataxia:** An unsteady, broad-based, staggering gait commonly referred to as "drunken gait".
- **Dysdiadochokinesia:** The inability to perform rapid, regular alternating movements, such as pronation and supination of the forearm.
- **Intention tremor:** A coarse trembling that occurs and worsens as a limb approaches its intended target.
- **Nystagmus:** Rhythmic, to-and-fro oscillatory movements of the eyeballs.
- **Scanning speech:** Speech that is disjointed, jerky, and explosive.

_Mnemonic to remember the clinical signs of cerebellar lesions:_ **DANISH**

- **D**ysdiadochokinesia
- **A**taxia
- **N**ystagmus
- **I**ntention tremor
- **S**canning speech
- **H**ypotonia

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
