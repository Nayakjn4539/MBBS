---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 34
---

# Temper tantrums
Temper tantrums are dramatic, extreme outbursts of anger and frustration commonly seen in toddlers. They are considered a normal part of childhood development and represent an abnormal attention-seeking technique or a severe emotional reaction to physical or psychological provocation. 

*   **Age of Onset:** Typically begin between 12 to 18 months of age.
*   **Peak Incidence:** Around 2 to 3 years of age.
*   **Resolution:** Usually subside gradually by the age of 4 to 6 years as the child's language skills and emotional regulation improve.

### **Clinical Features**
Tantrums are highly dramatic and can be distressing for the parents to witness. Common manifestations include:
*   Intense crying and screaming.
*   Dropping to the floor and violent thrashing of the limbs.
*   Aggressive behaviors such as biting, hitting, pushing, and throwing objects.
*   Self-injurious actions like head banging.
*   In some extreme cases, children may voluntarily induce vomiting during the episode.

### **Etiology and Triggers**
The core underlying issue in a tantrum is the child's inability to cope with frustration and a lack of control over their environment.
*   **Desire for Autonomy:** Toddlers have a strong desire to be "in charge" of their actions, which is frequently thwarted by parental limits or their own physical limitations (e.g., wanting to use adult cutlery but lacking the necessary fine motor skills).
*   **Inconsistent Parenting:** Receiving mixed messages from different caregivers (e.g., one parent allows a behavior while the other forbids it) perpetuates the behavior.
*   **Secondary Gain:** If a tantrum successfully forces the parent to yield to the child's demands, the behavior is heavily reinforced.
*   **Fatigue and Hunger:** Physical stressors significantly lower a toddler's threshold for frustration.

### **Differential Diagnosis**
While usually benign, extreme or atypical episodes must be differentiated from underlying medical pathologies or neurodevelopmental disorders.

| Feature | Temper Tantrums | Epileptic Seizures |
| :--- | :--- | :--- |
| **Provocation** | Always precipitated by a trigger (anger, frustration, being denied a request). | Usually unprovoked and spontaneous. |
| **Behavioral Pattern** | Complex, goal-directed, and changeable thrashing. | Stereotypic, rhythmic, and non-purposeful clonic movements. |
| **Consciousness** | Fully preserved, though the child is highly agitated. | Usually lost or significantly altered (except in simple focal seizures). |
| **Autonomic Signs** | Facial flushing, sweating due to exertion. | Cyanosis, pallor, or drooling may occur. |
| **Resolution** | Resolves when the child is distracted, exhausted, or gets their way. | Resolves spontaneously; followed by a post-ictal state of drowsiness. |

*Note: Tantrums must also be distinguished from [[Breath-holding spells]], which are reflex events where the child stops breathing at full expiration following a bout of crying, leading to cyanosis or pallor.*

> [!warning] Diagram Alert
> Flowchart detailing the stepwise behavioral management of a child presenting with temper tantrums, starting from trigger identification to specific parental interventions

### **Management Strategies**
The management of temper tantrums relies entirely on behavioral modification and educating the caregivers. The physician's role is largely supportive, providing assurance that the condition is a normal developmental phase.

**1. Establish Reasonable Expectations**
*   Parents must align their demands with the child's developmental level.
*   Excessive or unrealistic expectations often stem from the parents' own unmet needs and heavily frustrate the child.

**2. Ignore the Bad, Praise the Good (Extinction Strategy)**
*   Children throw tantrums to elicit a response. If the tantrum gains no reaction (positive or negative), the child gets bored, and the behavior eventually extinguishes.
*   Conversely, good behavior should be met with immediate cuddles, attention, and praise to reinforce positive actions.

**3. "Time Out" Technique**
*   Involves placing the child alone in a safe, unstimulating environment to calm down.
*   Used for short, age-appropriate periods (typically 1 minute per year of age).

**4. Absolute Consistency**
*   Consistency is the most crucial element. Children thrive on certainty and respond poorly to parents reacting differently on different days.
*   Inconsistent punishment teaches the child to manipulate the parent's mood rather than understand world rules.

**5. Distraction and Harm Prevention**
*   Diverting the child's attention to a new activity before the tantrum fully escalates can successfully abort the episode.
*   During violent outbursts, parents must stay calm and ensure the child is protected from injuring themselves (e.g., placing a pillow under their head if they are head banging).

**6. "Win Sometimes" (Pick Your Battles)**
*   Parents should understand that not every minor unreasonable demand is worth a battle. Allowing the toddler to occasionally "win" harmless requests prevents unnecessary conflict.

**Mnemonic for Tantrum Management: CALM**
*   **C** - **Consistency** in parenting approach.
*   **A** - **Acknowledge** developmental limits (set reasonable expectations).
*   **L** - **Leave alone** (ignore bad behavior / utilize time-outs).
*   **M** - **Manage safety** (prevent self-injury).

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
