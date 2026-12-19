---
status: pending
tags: []
subject: Physiology
topic: Limbic System
up: 1332
---
# Limbic System

### Anatomical Organization of the Limbic System

The limbic system is a complex, interconnected network of phylogenetically old cortical areas and subcortical areas located at the base of the brain. The term "limbic" means "border," reflecting its anatomical position forming a ring around the brainstem. It was previously termed the "visceral brain" by MacLean because of its profound influence on autonomic responses and visceral functions.

The structures of the limbic system are broadly categorized into the limbic lobe and associated subcortical structures.

#### 1. The Limbic Lobe
The limbic lobe consists of a ring of paleocortex on the medial and ventral surfaces of each cerebral hemisphere. It includes:
*   Cingulate gyrus
*   Subcallosal gyrus
*   Parahippocampal gyrus (including the subiculum)
*   Hippocampal formation (comprising the dentate gyrus and the [[hippocampus]])

#### 2. Subcortical Structures
These structures are situated deep within the brain and are divided into two main groups:
*   **Diencephalic Components:**
    *   Hypothalamus (including the mammillary bodies)
    *   Epithalamus (including the habenula)
    *   Anterior thalamic nuclei
*   **Other Subcortical Components:**
    *   [[Amygdala]]
    *   Nucleus accumbens
    *   [[Septal nuclei]]
    *   [[Prefrontal cortex]] (anterior and inferior components of the frontal lobe)

> [!warning] Diagram Alert
> A sagittal cross-section of the brain illustrating the anatomical ring of the limbic lobe surrounding the diencephalon, highlighting the hippocampus, amygdala, and hypothalamus

---

### The Papez Circuit

The structures of the limbic system are extensively interconnected by circuitous tracts. The most prominent is the [[Papez circuit]], originally described by James Papez as the neural pathway forming the basis for emotional experiences. 

**Pathway of the Papez Circuit:**
1.  Signals originate in the hippocampus.
2.  Travel via the fornix to the mammillary bodies of the hypothalamus.
3.  Project to the anterior thalamic nuclei via the mammillothalamic tract.
4.  Relay from the anterior thalamus to the cingulate gyrus via thalamic radiations.
5.  Return from the cingulate gyrus back to the hippocampus.

---

### Functions of the Limbic System

The limbic system primarily controls emotional behavior, motivation, learning, and vegetative functions. 

*Mnemonic to remember core limbic functions:* **HOME**
*   **H**omeostasis (via Hypothalamus)
*   **O**lfaction (via connections to the olfactory cortex)
*   **M**emory & Learning (via Hippocampus)
*   **E**motions & Drives (via Amygdala and Nucleus accumbens)

| Primary Structure | Key Physiologic Functions |
| :--- | :--- |
| **Hypothalamus** | Serves as the central coordinating element of the limbic system. Controls vegetative functions, endocrine functions, arterial pressure, temperature regulation, and [[thirst]]. |
| **Hippocampus** | Essential for the consolidation of short-term memory into [[long-term memory]] and spatial navigation. |
| **Amygdala** | Mediates emotions of rage and fear, coordinates autonomic responses to emotional stimuli, and influences sexual behavior. |
| **Nucleus accumbens** | Functions as the major reward center of the brain; highly involved in motivation, pleasure, and addiction. |

---

### Associated Neurotransmitter Systems

The limbic system is heavily modulated by diverse neurotransmitter systems originating in the brainstem and basal forebrain:
*   **Dopaminergic System:** The [[mesolimbic dopaminergic system]] projects from the ventral tegmental area to the nucleus accumbens and prefrontal cortex, playing a central role in the [[reward system]] and addiction.
*   **Cholinergic System:** Cholinergic neurons from the basal forebrain complex (including the septal nuclei and nucleus basalis of Meynert) project extensively to the hippocampus and neocortex, facilitating learning and memory.
*   **Serotonergic System:** Fibers from the raphe nuclei project to the hypothalamus and limbic system to regulate mood and sleep-wake cycles.

---

### Applied Physiology & Clinical Aspects

#### Alzheimer's Disease
Degeneration of the cortical cholinergic neurons that project from the nucleus basalis of Meynert (substantia innominata) to the hippocampus and amygdala is a hallmark of [[Alzheimer's disease]]. This loss of [[acetylcholine]] transmission severely impairs the memory consolidation functions of the limbic system, leading to profound senile dementia.

#### Kluver-Bucy Syndrome
Bilateral destruction of the anterior temporal lobes, particularly the amygdala, leads to [[Kluver-Bucy syndrome]]. Patients present with profound behavioral changes, including:
*   Loss of fear and aggression (docility)
*   Extreme curiosity and oral exploratory behavior (hyperorality)
*   Hypersexuality
*   Visual agnosia (inability to recognize objects visually)

#### Hypothalamic Syndromes
Because the hypothalamus is the primary output node of the limbic system controlling vegetative functions, lesions here can result in profound endocrine dysfunctions, severe obesity or emaciation (due to disruptions in the [[satiety center]] or feeding centers), and fatal disruptions in temperature regulation.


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
