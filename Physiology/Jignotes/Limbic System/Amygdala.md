---
status: pending
tags: []
subject: Physiology
topic: Limbic System
up: 1333
---

# Amygdala

## Anatomy and Location
The amygdala is a subcortical structure located within the medial aspect of the temporal lobe. It is a critical component of the limbic system (along with structures like the [[hippocampus]], [[septal nuclei]], and cingulate gyrus) and lies closely apposed to the anterior end of the hippocampus. 

> [!warning] Diagram Alert
> cross section of the human brain showing the limbic system structures including the amygdala hippocampus and hypothalamus

## Functional Connections
The amygdala functions as a major integrating center for emotions and motivation, acting through multiple complex neural circuits:
*   **Afferent Inputs:** It receives sensory information, including inputs from midbrain pain pathways (such as the spinomesencephalic tract), which allows noxious stimuli to trigger emotional responses. It also receives cholinergic projections from the nucleus basalis of Meynert.
*   **Efferent Outputs:** 
    *   It projects to the medial frontal cortex and anterior cingulate gyrus to trigger emotional or avoidance responses when faced with recurring painful stimuli.
    *   It projects to the nucleus accumbens (a major reward center in the [[basal ganglia]]), signaling pleasurable events in response to dopaminergic input. 

## Physiological Functions
The amygdala is heavily involved in shaping behavioral and emotional responses to environmental stimuli.

### 1. Processing of Emotion and Fear
The primary role of the amygdala is conditioning the association of fear with painful or noxious stimuli. When an individual encounters a stimulus previously associated with pain, the amygdala triggers the appropriate emotional or avoidance response.

### 2. Learning and Memory
While the hippocampus is primarily responsible for [[explicit memory]] (declarative memory), the amygdala is essential for [[implicit memory]] (nondeclarative memory). 
*   **Associative Learning:** It plays a central role in classical conditioning, particularly in fear conditioning, where an unconditioned stimulus (like pain) becomes paired with a conditioned stimulus.
*   It does not require conscious awareness to process these reflexive motor or perceptual skills.

### 3. Motivation and Reward
Because of its projections to the nucleus accumbens, the amygdala participates in the brain's reward system, contributing to motivated behaviors, pleasure, and the physiological basis of addiction. 

## Clinical Significance 

| Pathology / Dysfunction | Description & Manifestations |
| :--- | :--- |
| **Bilateral Amygdala Lesions** | Destruction of the amygdaloid nuclei bilaterally leads to a state of extreme placidity. The individual becomes completely undisturbed by major irritating stimuli and loses the normal fear or rage responses. |
| **[[Kluver-Bucy Syndrome]]** | A neurobehavioral syndrome resulting from bilateral lesions of the amygdala and surrounding temporal structures. Features include profound placidity, hyperorality, hypersexuality, and visual agnosia. |
| **[[Alzheimer's Disease]]** | While memory loss originates primarily in the hippocampus, the degeneration of cholinergic neurons projecting to the amygdala from the nucleus basalis of Meynert significantly contributes to the cognitive and emotional decline seen in this condition. |

### Mnemonic
To easily remember the main function of the amygdala, think:
**"Amy G. Dala is always Emotional and Afraid!"** 
*(Helps recall that the amygdala controls **E**motions, specifically **A**nger and **F**ear).*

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
