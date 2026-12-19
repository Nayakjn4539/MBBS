---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1538
---

# Pavlovs classical conditioning reflex experiments on salivation in dogs

### Overview of Pavlov's Classical Conditioning 

Ivan Petrovich Pavlov (1849–1936), an experimental physiologist, won the Nobel Prize in Physiology or Medicine in 1904 for his foundational work on the mechanics of digestion. His detailed studies on the nervous relations of the alimentary tract led to the discovery of the conditioned reflex, a fundamental concept of associative learning. 

A conditioned reflex is defined as a reflex response to a stimulus that previously elicited little or no response, which is acquired by repeatedly pairing that stimulus with another stimulus that normally produces an innate response.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of Pavlov's classical conditioning in dogs, illustrating the relationship between the unconditioned stimulus, conditioned stimulus, and resulting salivation

### Key Terminology in Pavlov's Experiment

To understand the experiment, the variables are broken down into specific physiological and behavioral components:
*   **Unconditioned stimulus (UCS / US):** A stimulus that normally produces an innate, unlearned response. In Pavlov's experiment, the UCS was the meat placed in the dog's mouth.
*   **Unconditioned response (UCR):** The innate physiological response to the UCS. [[Salivary secretion]] caused by the physical contact of food with the mouth cavity is present since birth and does not require learning.
*   **Conditioned stimulus (CS):** A previously neutral stimulus that, after repeated association with the UCS, comes to trigger a response. Pavlov used an auditory stimulus, specifically the ringing of a bell.
*   **Conditioned response (CR):** The learned physiological response to the previously neutral CS. In this case, it is the salivary secretion in response to the bell alone.

### The Experimental Process

Pavlov's experiments on salivation in dogs followed a highly structured sequence to establish associative learning:
1.  **Baseline / Pre-conditioning:** The meat (UCS) naturally induced salivation (UCR). The ringing of the bell (CS) elicited no salivary response.
2.  **The Conditioning Phase:** The bell was rung just before the meat was placed in the dog's mouth. This pairing of the conditioned stimulus (bell) and the unconditioned stimulus (meat) was repeated a sufficient number of times.
3.  **Post-conditioning:** Eventually, the bell alone was able to stimulate salivary secretion. The conditioned stimulus produced the response even in the complete absence of the unconditioned stimulus.

### Physiological Basis of the Conditioned Salivary Reflex

While normal reflex salivation relies on mechanical and chemical receptors in the mouth, conditioned salivation demonstrates the profound influence of higher cortical centers on visceral functions:
*   **Central Triggers:** Salivary secretion is initiated even before a meal is taken into the mouth as a result of central triggers prompted by thinking about, seeing, smelling, or hearing cues associated with food. 
*   **Neural Pathway:** Cognitive inputs (like an auditory tone) are processed in the brain and translated into an increase in excitatory parasympathetic outflow to the [[salivary glands]]. 
*   **Adaptation and Learning:** These responses are not present at birth; rather, they are learned through social and environmental factors over time, establishing a robust conditioned reflex.

> **Mnemonic for Classical Conditioning Variables:**
> **U**nconditioned = **U**nlearned (Natural reflex: Meat → Salivation)
> **C**onditioned = **C**reated/Learned (Acquired reflex: Bell → Salivation)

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
