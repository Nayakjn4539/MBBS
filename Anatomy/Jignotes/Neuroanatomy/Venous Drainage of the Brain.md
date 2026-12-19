---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1007
---
# Venous Drainage of the Brain

### Characteristics of Cerebral Veins
The venous drainage of the brain operates through a highly complex and densely branching network of vessels. Cerebral veins present several unique structural and functional characteristics:
*   They possess extremely thin walls that completely lack muscular tissue.
*   They are devoid of valves, allowing for potential bidirectional blood flow depending on pressure gradients.
*   They do not accompany the cerebral arteries.
*   They pierce the arachnoid mater and the inner meningeal layer of the dura mater to empty into the dural venous sinuses.

> [!warning] Diagram Alert
> anatomical drawing showing the superficial and deep cerebral veins draining into the dural venous sinuses

### Superficial (External) Cerebral Veins
The superficial cerebral veins are primarily responsible for draining the cerebral cortex and the subcortical white matter. They are broadly grouped into superior, middle, and inferior categories.

**1. Superior Cerebral Veins**
*   Consist of 8 to 12 veins that drain the superolateral and medial surfaces of the cerebral hemispheres.
*   They ascend to the superomedial border of the hemisphere to empty into the superior sagittal sinus.
*   **Anatomical Adaptation:** Anterior veins join the sinus at right angles, whereas the larger posterior veins are directed obliquely forwards, against the direction of blood flow in the sinus. This arrangement prevents the veins from collapsing when intracranial pressure rises.

**2. Middle Cerebral Veins**
*   **Superficial Middle Cerebral Vein:** Drains most of the lateral surface of the cerebral hemisphere. It runs along the lateral fissure (of Sylvius) and ends predominantly in the [[cavernous sinus]].
*   **Deep Middle Cerebral Vein:** Drains the insular region. It joins the anterior cerebral and striate veins to form the basal vein (of Rosenthal).

**3. Anastomotic Veins**
These provide crucial collateral communication between the major superficial veins and the venous sinuses:
*   **Superior Anastomotic Vein (of Trolard):** Connects the superficial middle cerebral vein to the superior sagittal sinus.
*   **Inferior Anastomotic Vein (of Labbé):** Connects the superficial middle cerebral vein to the transverse sinus.

> **Mnemonic:** 
> **T**rolard is **T**op (Superior anastomotic vein).
> **L**abbé is **L**ower (Inferior anastomotic vein).

**4. Inferior and Anterior Cerebral Veins**
*   **Inferior Cerebral Veins:** Drain the orbital surface of the frontal lobe and the tentorial surface of the hemisphere, emptying into the superior cerebral veins, superior sagittal sinus, cavernous sinus, and transverse sinuses.
*   **Anterior Cerebral Veins:** Drain the corpus callosum and the anterior part of the medial surface of the hemisphere, terminating in the basal vein.

### Deep (Internal) Cerebral Veins
The deep cerebral veins drain the interior structures of the cerebral hemisphere, including the basal nuclei, thalamus, and deep white matter.

*   **Internal Cerebral Veins:** There are two internal cerebral veins, one on each side. Each is formed at the interventricular foramen (of Monro) by the union of the thalamostriate vein and the choroidal vein. They run posteriorly and parallel to each other within the tela choroidea of the third ventricle.
*   **Basal Vein (of Rosenthal):** Formed at the anterior perforated substance by the union of the deep middle cerebral vein, anterior cerebral vein, and striate veins. It winds posteriorly around the cerebral peduncle of the midbrain.
*   **Great Cerebral Vein (of Galen):** A short, single, median vessel formed by the union of the two internal cerebral veins beneath the splenium of the corpus callosum. It receives tributaries from the basal veins, pineal body, colliculi, and cerebellum, and curves sharply upwards to terminate in the straight sinus.

| Feature | Superficial Cerebral Veins | Deep Cerebral Veins |
| :--- | :--- | :--- |
| **Primary Drainage Area** | Cerebral cortex and subcortical white matter | Thalamus, basal nuclei, choroid plexus, deep white matter |
| **Major Vessels** | Superior, middle, and inferior cerebral veins; Anastomotic veins (Trolard, Labbé) | Internal cerebral veins, Basal vein of Rosenthal, great cerebral vein of Galen |
| **Termination Points** | Superior sagittal, cavernous, and transverse sinuses | Straight sinus (via the great cerebral vein) |

### Venous Drainage of the Brainstem and Cerebellum
*   **Midbrain:** Drained by veins that open into the basal vein or the great cerebral vein.
*   **Pons:** Drained by pontine veins that open into the basal vein, cerebellar veins, petrosal or transverse sinuses.
*   **Medulla Oblongata:** Drained by veins that empty into the spinal veins, adjacent dural venous sinuses, or into the superior bulb of the internal jugular vein.
*   **Cerebellum:** Drained by cerebellar veins that empty into the great cerebral vein or adjacent venous sinuses (such as the straight, transverse, and occipital sinuses).

### Dural Venous Sinuses and Emissary Veins
*   **Dural Venous Sinuses:** Blood from the cerebral veins ultimately drains into these large, endothelial-lined channels situated between the endosteal and meningeal layers of the dura mater. They also absorb cerebrospinal fluid (CSF) via arachnoid villi and granulations. The venous blood eventually converges to exit the skull via the internal jugular veins.
*   **Emissary Veins:** Valveless veins that traverse the cranial bones to connect the intracranial dural venous sinuses with extracranial veins (e.g., veins of the scalp). They regulate intracranial venous pressure but can also act as conduits for the spread of infection into the cranial cavity.

### Clinical Anatomy
*   **Subdural Hemorrhage (Hematoma):** The superficial cerebral veins passing across the subarachnoid space to drain into the superior sagittal sinus are frequently referred to as "bridging veins". Severe head trauma or sudden anteroposterior displacement of the brain can cause these veins to tear. The resulting venous bleeding leads to a subdural hemorrhage, where blood accumulates between the dura mater and the arachnoid mater, forming a characteristic crescent-shaped hematoma on imaging.
*   **Cavernous Sinus Thrombosis:** Infections of the face (the "danger triangle") or orbits can spread intracranially via the facial and ophthalmic veins, which communicate with the cavernous sinus. This can result in a life-threatening thrombosis of the sinus, compressing structures coursing through it, such as cranial nerves III, IV, V1, V2, and VI.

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
