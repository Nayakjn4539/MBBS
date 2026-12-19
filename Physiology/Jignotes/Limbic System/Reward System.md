---
status: pending
tags: []
subject: Physiology
topic: Limbic System
up: 1338
---

# Reward System

### Physiology of the Reward System

The `Reward System is a crucial functional component of the `Limbic System` that generates pleasurable feelings in response to certain stimuli. This system strongly influences motivation, ingestive behavior, and addiction.

Brain areas can be broadly categorized based on the feelings they elicit upon stimulation:

- **Rewarding (Pleasure):** ~35% of brain areas.
- **Aversive (Displeasure/Avoidance System):** ~5% of brain areas.
- **Neutral:** ~60% of brain areas.

#### Anatomical Components of the Reward System

The reward or pleasure center is not a single structure but a network of interconnected regions in the brain, primarily relying on the mesocortical dopaminergic neurons and the [[mesolimbic dopaminergic system]].

- **Nucleus Accumbens**: Located in the forebrain, it acts as the major reward and pleasure center of the brain. It signals pleasurable events in response to specific neurotransmitter inputs.
- **Ventral Tegmental Area (VTA)**: A midbrain structure that sends direct projections to the `nucleus accumbens` and `frontal cortex.
- **[[Prefrontal Cortex]]**: The target of `dopaminergic neurons projecting from the VTA, involved in the conscious processing of reward and motivated behaviors.
- **[[Amygdala]]**: A key structure of the `Limbic System` that conditions the association of stimuli with emotional responses and sends direct projections to the `nucleus accumbens`.

> [!warning] Diagram Alert
> flowchart showing the reward pathway projecting from the ventral tegmental area to the nucleus accumbens and prefrontal cortex via dopaminergic transmission

#### Neurochemistry of Reward

The primary chemical driver of the `Reward System` is the neurotransmitter [[Dopamine Precursor - Levodopa|dopamine]].

- `Dopamine` is synthesized and released by neurons originating in the `Ventral Tegmental Area`.
- The released `dopamine` acts primarily on **D3 receptors** located within the `nucleus accumbens` to generate feelings of reward, laughter, pleasure, and drive.

| Feature                      | Description                    |
| :--------------------------- | :----------------------------- |
| **Primary Neurotransmitter** | `Dopamine`                     |
| **Primary Receptor**         | `D3 receptors`                 |
| **Source Nucleus**           | `Ventral Tegmental Area` (VTA) |
| **Primary Target Nucleus**   | `Nucleus accumbens`            |

> **Mnemonic for the Reward Pathway:**
> **V**ery **N**ice **P**leasure
> **V** = **V**entral Tegmental Area (Source)
> **N** = **N**ucleus accumbens (Target)
> **P** = **P**refrontal cortex (Conscious processing)

#### Applied Physiology: Motivation and Addiction

Neurons in the `ventral tegmental area` and `nucleus accumbens` govern motivated behaviors, but this same circuitry is highly susceptible to hijacking by substances of abuse.

**Addiction**
Addiction is defined as the repeated and compulsive use of a substance despite profound negative health consequences.

- **Common Addictive Substances:** `Opioids (such as [[morphine]] and [[heroin]]), [[cocaine]], `amphetamine, `alcohol, `cannabinoids, and [[nicotine]].
- **Mechanism of Addiction:** Although these drugs possess vastly different chemical structures and primary mechanisms, they share a common final pathway: **they all increase the amount of `dopamine` available to bind to `D3 receptors` in the `nucleus accumbens`**. This massive dopamine surge reinforces the drug-taking behavior, overriding normal physiological motivation.

**[[Alzheimer's Disease]] Correlation**
Interestingly, the `nucleus accumbens`—beyond its role in reward—is also identified as the most common site for the accumulation of the plaques and tangles associated with the pathogenesis of `Alzheimer's disease`.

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
