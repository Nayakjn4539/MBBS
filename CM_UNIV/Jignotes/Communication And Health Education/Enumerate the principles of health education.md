---
status: pending
tags: []
subject: Community medicine
topic: Communication And Health Education
up: 604
---

# Enumerate the principles of health education

<u>**Principles of Health Education**</u>

Health education cannot simply be "given" to one person by another; it involves a continuous two-way process of teaching and learning. To ensure a permanent change in health behavior, the following **12 core principles** must be applied.

**1. Credibility**
*   The message must be perceived as trustworthy by the receiver.
*   It should be strictly based on scientific facts and remain compatible with local culture, educational systems, and social goals. 

**2. Interest**
*   People only listen to things that interest them.
*   Health teaching should always relate to the **"felt-needs"** (needs the people feel about themselves) of the community. 
*   If people have unrecognized needs, the educator must first create awareness to convert them into felt needs.

**3. Participation**
*   Participation is the *key word* in health education, based on the psychological principle of active learning.
*   The Alma-Ata Declaration states that people have a right and duty to participate individually and collectively in their health care. Without it, health programs are unlikely to succeed.

**4. Motivation**
*   Motivation is the awakening of a fundamental desire to learn.
*   *Primary motives* are inborn desires (e.g., survival, hunger), while *secondary motives* are created by outside forces (e.g., praise, rewards, rivalry). 
*   Motivation is contagious; one motivated person can inspire an entire group.

**5. Comprehension**
*   The educator must know the literacy and understanding level of the audience. 
*   Always communicate in the local language and **avoid complex scientific jargon**.

**6. Reinforcement**
*   Few people can learn entirely new concepts in a single session; repetition at intervals is crucial.
*   Without reinforcement, individuals often revert to their pre-awareness stage.

**7. Learning by Doing**
*   Learning is an action-process, not just memorization.
*   *Chinese Proverb:* "If I hear, I forget; if I see, I remember; if I do, I know".

**8. Known to Unknown**
*   Teaching should systematically proceed from the *concrete to the abstract*, from the *simple to the complicated*, and from the *known to the unknown*.
*   Use the existing knowledge of the people as "pegs" to hang new knowledge on.

**9. Setting an Example**
*   The health educator must practice what they preach. 
*   *Example:* A doctor explaining the hazards of tobacco will fail to convince patients if he himself is a smoker.

**10. Good Human Relations**
*   Sharing information happens most easily between people who share a good relationship. 
*   The educator must be friendly, sympathetic, and considerate of the people's problems.

**11. Feedback**
*   Feedback is a key concept of the systems approach. 
*   The educator must modify the elements of communication (message, channel) based on the feedback received from the audience.

**12. Leaders**
*   People learn best from those they respect and regard. 
*   Community penetration is best achieved through local opinion leaders (e.g., village headman, school teacher), as they act as powerful agents of change.

***

<u>**Mnemonic to Remember the Principles**</u>

Here is a funny and easy-to-remember mnemonic to instantly recall all 12 principles during your exams:
**"<u>C</u>ats <u>I</u>n <u>P</u>ajamas <u>M</u>ake <u>C</u>razy <u>R</u>oars, <u>L</u>eaping <u>K</u>angaroos <u>S</u>ee <u>G</u>iant <u>F</u>lying <u>L</u>emons"**

| Letter | Mnemonic Word | Principle of Health Education |
| :--- | :--- | :--- |
| **C** | **C**ats | **C**redibility |
| **I** | **I**n | **I**nterest |
| **P** | **P**ajamas | **P**articipation |
| **M** | **M**ake | **M**otivation |
| **C** | **C**razy | **C**omprehension |
| **R** | **R**oars | **R**einforcement |
| **L** | **L**eaping | **L**earning by doing |
| **K** | **K**angaroos | **K**nown to unknown |
| **S** | **S**ee | **S**etting an example |
| **G** | **G**iant | **G**ood human relations |
| **F** | **F**lying | **F**eedback |
| **L** | **L**emons | **L**eaders |

***

<u>**Clinical Relevance**</u>

When treating chronic non-communicable diseases like Diabetes or Hypertension, prescribing pills is only half the battle. A physician *must* act as a health educator to ensure lifestyle modification. 
*   If you tell an illiterate patient from a village to "restrict saturated fats to improve your lipid profile", you violate the principle of **Comprehension**. Instead, relate to their **Known** diet and advise reducing *ghee* or *butter*.
*   If you just hand them a diet chart and never follow up, you violate **Reinforcement** and **Feedback**.
*   When demonstrating how to inject insulin, having the patient do it in front of you ensures **Learning by Doing**.

> [!warning] Diagram Alert
> A cyclic flowchart demonstrating the interaction of the 12 Principles of Health Education. The cycle starts with identifying "Felt Needs" (Interest), leading to Motivation and Participation, utilizing Comprehension and Known-to-Unknown methods, ensuring Learning by Doing, taking Feedback, and using Reinforcement to sustain the newly adopted health behavior.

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
