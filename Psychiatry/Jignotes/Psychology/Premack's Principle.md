---
status: pending
tags: []
subject: Psychiatry
topic: Psychology
up: 248
---

# Premack's Principle

# Premack's Principle in Behavioral Psychology

**Definition and Core Concept**
Premack's Principle, formulated by researcher David Premack, is a foundational concept in operant conditioning and learning theory. The principle dictates that for any individual, access to a *highly preferred action* can be utilized as a reward to reinforce a *less preferred action*. 

In clinical and developmental psychology, this is framed as encouraging a patient or child to perform a **Low-Frequency Behavior (LFB)** in order to attain access to a **High-Frequency Behavior (HFB)**. 

**The "Grandma's Rule" Mnemonic**
A highly effective and common way to remember this concept is by its colloquial name: **Grandma's Rule**. 
* *The Rule:* "You cannot have your dessert (*highly preferred / HFB*) until you finish your vegetables (*less preferred / LFB*)."
* By placing the desirable activity strictly contingent upon the completion of the unpleasant activity, the unpleasant activity is heavily reinforced.

### Mechanisms of Action

1. **Preference Testing and Allocation:** 
   To identify what will work as an effective reinforcer for a specific patient, the clinician simply observes how the individual allocates their time when their access to activities is completely free and unconstrained. The activity they spend the most time doing is their highest preference.
2. **Relativity of Reinforcement:** 
   There is nothing inherently special about food, money, or any specific activity acting as a reinforcer. Reinforcement is entirely relative to the individual's unique hierarchy of preferences. 
   * *Example:* If a child naturally spends more time eating candy than playing pinball, access to candy will strongly reinforce the act of playing pinball. Conversely, if another child prefers pinball over candy, access to the pinball machine will successfully reinforce the act of eating candy.
3. **The Deprivation Refinement:**
   Modern learning theory has refined this principle to note that even a *less-preferred* behavior can act as a reinforcer for a *more-preferred* behavior, provided the organism has been artificially deprived of the low-preference behavior falling below its ordinary baseline level.

### Clinical Applications in Psychiatry

* **Behavior Modification Programs:** Widely used in token economies, inpatient psychiatric milieus, and pediatric behavioral shaping.
* **Overcoming Treatment Resistance:** Patients with low motivation (e.g., in depression or ADHD) can be guided to link daily functional tasks (showering, taking medications) to their most frequent comforting behaviors (watching a specific television show, engaging in a hobby).

### Structuring the Contingency 

Target: Low-Frequency Behavior (LFB) | Reward: High-Frequency Behavior (HFB) | Clinical Application & Outcome
--- | --- | ---
• Completing school homework<br>• Performing daily hygiene routines<br>• Taking prescribed psychiatric medication | • Playing video games<br>• Utilizing screen/tablet time<br>• Spending time with friends | • **Outcome:** The aversive or mundane task is completed efficiently to unlock the desired activity.<br>• **Application:** Essential for structuring parenting interventions in childhood ADHD and Oppositional Defiant Disorder (ODD).
• Engaging in physical exercise<br>• Attending a therapy session<br>• Completing exposure therapy homework | • Eating a favorite meal<br>• Engaging in a preferred hobby<br>• Watching a movie | • **Outcome:** Overcomes behavioral avoidance by linking recovery-oriented tasks with guaranteed gratification.<br>• **Application:** Useful in treating depression (behavioral activation) and anxiety disorders.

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
