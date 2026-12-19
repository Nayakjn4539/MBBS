---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1305
---

# Cerebellar Peduncles

The cerebellum is anatomically and functionally connected to the brainstem through three pairs of massive nerve fiber bundles known as the **cerebellar peduncles**. These pathways carry all the afferent (input) and efferent (output) fibers to and from the cerebellar cortex and [[deep cerebellar nuclei]].

> [!warning] Diagram Alert
> schema showing the lateral view of the brainstem and cerebellum, highlighting the superior, middle, and inferior cerebellar peduncles and their respective connections to the midbrain, pons, and medulla

### Overview of Connections

| Cerebellar Peduncle | Brainstem Connection | Primary Fiber Type |
| :--- | :--- | :--- |
| **Superior cerebellar peduncle** | Midbrain | Primarily Efferent (Output) |
| **Middle cerebellar peduncle** | Pons | Strictly Afferent (Input) |
| **Inferior cerebellar peduncle** | Medulla oblongata | Mixed (Afferent and Efferent) |

> **Mnemonic:** To remember the connections from superior to inferior, use **SMI - MPM**:
> **S**uperior = **M**idbrain
> **M**iddle = **P**ons
> **I**nferior = **M**edulla

---

### 1. Superior Cerebellar Peduncle (Brachium Conjunctivum)
The superior cerebellar peduncle connects the cerebellum to the midbrain and serves as the **major output pathway** of the cerebellum. 

*   **Efferent Fibers (Outputs):**
    *   Originates primarily from the non-GABAergic, excitatory cells of the deep cerebellar nuclei (especially the [[dentate nucleus]] and [[interposed nucleus]]).
    *   **Cerebellothalamic tract:** Ascending projections that target the ventral lateral nucleus of the thalamus, which then relays signals to the [[primary motor cortex]] to link the cerebellum to the cerebral motor areas.
    *   **Cerebellorubral tract:** Ascending projections targeting the red nucleus of the midbrain.
*   **Afferent Fibers (Inputs):**
    *   Carries a small number of incoming fibers, notably the **ventral spinocerebellar tract** which brings proprioceptive information from the limbs.

### 2. Middle Cerebellar Peduncle (Brachium Pontis)
The middle cerebellar peduncle connects the cerebellum to the pons. It is the largest of the three peduncles and is **strictly an afferent pathway**.

*   **Afferent Fibers (Inputs):**
    *   **Corticopontocerebellar tract:** Carries massive inputs from the contralateral cerebral cortex. 
    *   Fibers descend from the cortex, synapse in the basilar pontine nuclei, and then the transverse pontine fibers cross the midline to enter the contralateral cerebellar hemisphere via this peduncle. 
    *   This pathway informs the cerebellum about the "motor plan" initiated by the motor cortex.

### 3. Inferior Cerebellar Peduncle (Restiform Body)
The inferior cerebellar peduncle connects the cerebellum to the medulla oblongata. It is a **mixed pathway**, carrying significant volumes of both input and output fibers.

*   **Afferent Fibers (Inputs):**
    *   **Dorsal spinocerebellar tract:** Carries unconscious proprioceptive and exteroceptive impulses from muscle spindles and Golgi tendon organs of the lower limbs and trunk.
    *   **Cuneocerebellar tract:** Carries proprioceptive impulses from the upper limbs and upper thorax.
    *   **Olivocerebellar tract:** Arises from the inferior olivary nucleus and provides the critical **[[climbing fibers]]** to the Purkinje cells.
    *   **Vestibulocerebellar tract:** Conveys information regarding head position and equilibrium directly from the [[vestibular apparatus]] and vestibular nuclei.
*   **Efferent Fibers (Outputs):**
    *   Originates mainly from the [[fastigial nucleus]] and the [[vestibulocerebellum]] (flocculonodular lobe).
    *   **Fastigiobulbar tract / Fastigiovestibular tract:** Projects to the vestibular nuclei and reticular formation to modulate posture and balance.
    *   Includes the **uncinate gyrus** (or **hook bundle**), which is a crossed descending projection from the fastigial nucleus that exits via this peduncle.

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
