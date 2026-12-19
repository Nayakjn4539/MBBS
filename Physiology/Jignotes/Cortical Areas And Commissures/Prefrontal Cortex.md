---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1377
---

# Prefrontal Cortex

The prefrontal cortex is a highly developed region of the association cortex located at the anterior pole of the frontal lobe. It is extensively interconnected with various cortical and subcortical regions and serves as the primary center for human personality, complex cognition, and the regulation of emotional behaviors.

> [!warning] Diagram Alert
> Map of the cerebral cortex highlighting the prefrontal cortex in the anterior frontal lobe, including its major connections to the limbic system, thalamus, and ventral tegmental area

#### Anatomical Connections & Neurotransmission
*   **Limbic and Autonomic Integration:** The prefrontal cortex has powerful neocortical connections to basal forebrain structures, including the Adrenal Gland and [[amygdala]]. These pathways allow it to exert top-down control over visceral functions and emotional behaviors.
*   **Dopaminergic Input:** It receives significant projections from the mesocortical system (arising primarily from the ventral tegmental area of the midbrain). This dopaminergic pathway is highly involved in reward behavior, addiction, and is implicated in the pathophysiology of psychiatric disorders such as [[schizophrenia]].

#### Physiological Functions ("Executive Functions")
The prefrontal cortex is traditionally recognized as the locus of higher intellectual functions (or executive functions). 
*   **Personality and Behavior:** It acts as the seat of human personality, dictating appropriate social behavior and motivation.
*   **Complex Cognition:** It is responsible for multitasking, planning, and stringing together sequential tasks to reach complex goals. 
*   **Memory:** Working memory and the retention of [[explicit memory]] (also known as declarative memory—factual knowledge about people, places, and events) heavily depend on the integrity of the prefrontal cortex working in concert with the [[hippocampus]] and medial temporal lobe.
*   **Pain Modulation:** While it does not process the direct physical sensation of pain, it mediates the motivational-affective component of pain (the suffering and emotional distress associated with it).

> **Mnemonic for Prefrontal Cortex Functions:** 
> **PAMPER**
> **P**ersonality
> **A**ttention & Ambition
> **M**ultitasking & Memory (Explicit/Working)
> **P**lanning & Problem solving
> **E**xecutive functions
> **R**eward pathways (Target of the mesocortical dopamine system)

#### Applied Physiology: Prefrontal Lesions & Lobotomy
Historically, a surgical procedure known as a prefrontal lobotomy was performed to sever the neuronal connections between the prefrontal areas and the remainder of the brain. This was used to treat severe psychotic depression or intractable chronic pain before modern pharmacology was available. Today, bilateral damage is most commonly seen due to disease, trauma, or strokes.

**Clinical Features of Bilateral Prefrontal Cortex Lesions:**
Despite often maintaining normal basic motor functions and scoring normally on certain baseline intelligence tests, patients with bilateral damage to the prefrontal cortex are unable to function effectively in normal daily life.

| Feature | Clinical Manifestation |
| :--- | :--- |
| **Cognitive Deficits** | Loss of ability to solve complex problems; severe deficits in attention and planning. |
| **Task Execution** | Inability to multitask or sequence multiple parallel tasks to achieve complex goals. |
| **Behavioral Changes** | Loss of ambition and motivation; decreased aggressiveness; highly inappropriate social behavior. |
| **Pain Perception** | The physical sensation of pain remains intact, but the emotional response (motivational-affective component) is markedly reduced, relieving the psychological suffering of chronic pain. |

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
