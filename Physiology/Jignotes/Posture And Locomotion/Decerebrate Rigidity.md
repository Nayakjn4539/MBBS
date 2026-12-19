---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1249
---

# Decerebrate Rigidity

Decerebrate rigidity is a condition characterized by profound spasticity and hyperactive stretch reflexes occurring primarily in the antigravity muscles of the body. It manifests clinically as extreme extension of all four extremities, alongside extension of the neck and trunk.

#### Site of Lesion
*   The classical experimental model (Sherringtonian decerebration) involves a **midcollicular lesion**—a complete transection of the brainstem between the superior colliculus and [[inferior colliculus]] of the midbrain.
*   This transection lies **below the level of the red nucleus** but leaves the pontine reticular formation, medullary reticular formation, and [[vestibular apparatus]] intact.

> [!warning] Diagram Alert
> schematic drawing showing the levels of transection in the brainstem comparing decorticate midcollicular and spinal lesions and their effect on motor posturing

#### Pathophysiology and Mechanism
The regulation of posture relies on a balance between inhibitory and excitatory descending pathways acting on spinal motor neurons. Decerebrate rigidity is the clinical presentation of an extreme imbalance favoring excitation of extensor muscles.

1.  **Loss of Inhibitory Cortical and Subcortical Inputs:**
    *   The transection disconnects the cerebral cortex and [[basal ganglia]] from the lower brainstem.
    *   Normally, the corticospinal tract and [[rubrospinal tract]] provide collateral excitatory input to the medullary reticular system.
    *   The medullary reticular system (via the [[medullary reticulospinal tract]]) is primarily **inhibitory** to the antigravity muscles. Loss of cortical and rubrospinal drive suppresses this inhibitory system.
2.  **Unopposed Excitatory Descending Drive:**
    *   The **pontine reticular system** (via the [[pontine reticulospinal tract]]) and the **vestibular nuclei** (via the vestibulospinal tract) are highly intrinsically excitable.
    *   Because the inhibitory medullary system is suppressed, the excitatory signals from the pons and vestibular nuclei become massive and unopposed.
    *   These pathways powerfully stimulate the medial anterior motor neurons that innervate the axial and extensor musculature.

#### The Role of the Gamma Loop (Gamma Rigidity)
Classic decerebrate rigidity is predominantly a **gamma rigidity**.
*   The unchecked excitatory drive from the pontine reticulospinal tract selectively targets the **[[gamma motor neurons]]** ($\gamma$-motor neurons).
*   Hyperactivity of $\gamma$-motor neurons causes contraction of the polar ends of the [[intrafusal muscle fibers]].
*   This mechanically stretches the central receptor region of the [[muscle spindle]], dramatically increasing the firing rate of **Ia afferent fibers**.
*   The Ia afferent fibers enter the spinal cord and monosynaptically activate the **[[alpha motor neurons]]** ($\alpha$-motor neurons), leading to massive contraction of the [[extrafusal muscle fibers]] (spasticity).
*   *Key Experimental Proof:* If the dorsal roots of the spinal cord are severed (cutting the Ia afferent fibers), the rigidity in that limb is completely abolished, proving that the rigidity depends on the intact sensory feedback of the gamma loop.

#### Decerebrate vs. Decerebellate Rigidity
| Feature | Decerebrate Rigidity (Gamma Rigidity) | Decerebellate Rigidity (Alpha Rigidity) |
| :--- | :--- | :--- |
| **Lesion Site** | Midcollicular transection | Midcollicular transection + removal of the anterior lobe of cerebellum |
| **Primary Mechanism** | Unopposed excitation of gamma motor neurons via the pontine reticular system. | Loss of cerebellar inhibition on the [[fastigial nucleus]] leads to massive direct excitation of the vestibular nuclei. |
| **Motor Neuron Driven** | Indirectly drives alpha motor neurons via the gamma loop. | Directly drives **alpha motor neurons** (bypassing the muscle spindle). |
| **Effect of Dorsal Root Section** | Rigidity is **abolished** (relies on sensory feedback). | Rigidity **persists** (does not rely on sensory feedback). |

#### Clinical Correlates
In humans, a decerebrate posture is an ominous neurological sign usually indicating severe brainstem damage. 
*   **Common Causes:** Large space-occupying lesions (such as tumors, hemorrhages, or strokes) that cause **uncal herniation** or central herniation.
*   **Presentation:**
    *   The patient is comatose with fixed and dilated pupils and absent eye movements.
    *   Upper and lower extremities are extended, rigidly pronated, and internally rotated.
    *   Breathing patterns are severely disrupted, often presenting as **[[Cheyne-Stokes respiration]]** progressing to apnea.

#### Comparison: Decorticate vs. Decerebrate Posturing
| Clinical Posture | Lesion Level | Upper Extremities | Lower Extremities | Pathophysiological Hallmark |
| :--- | :--- | :--- | :--- | :--- |
| **[[Decorticate rigidity]]** | Above the red nucleus (cerebral hemispheres/internal capsule) | **Flexed** towards the chest | **Extended** | Intact rubrospinal tract dominates, driving upper extremity flexion. |
| **Decerebrate rigidity** | Below the red nucleus (midbrain/pons) | **Extended** and pronated | **Extended** | Disruption of rubrospinal tract; unopposed vestibulospinal tract and reticulospinal tract drive global extension. |

> **Mnemonic for Posturing:**
> *   **DeCORticate** posture: The hands move towards the "**core**" (flexion of the arms). Indicates damage is higher up.
> *   **dEcErEbratE** posture: Characterized by lots of "**E**"s – **E**xtension of both arms and legs. Indicates worse outcome (damage extended lower into the brainstem).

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
