---
status: pending
tags: []
subject: Psychiatry
topic: Personality And Related Disorders
up: 163
---

# Dialectical Behavioural Therapy

# Dialectical Behavioural Therapy (DBT)

## Overview and Core Philosophy
Dialectical Behavioural Therapy (DBT) is an evidence-based, highly structured form of cognitive-behavioral therapy (CBT) originally developed by psychologist Marsha Linehan. It was specifically designed because patients with profound affective dysregulation, severe suicidal ideation, and self-destructive behaviors did not respond adequately to standard CBT or traditional psychodynamic psychotherapy. 

The core vulnerability targeted by DBT is **emotional dysregulation**. The fundamental premise of the therapy revolves around *dialectics*—the concept that two seemingly opposite ideas can be true at the same time. This allows patients to create a new, synthesized way of viewing their situations, effectively balancing the need for **change** (skill-building and modifying maladaptive behaviors) with **acceptance** (validation of the patient's current emotional state and suffering). 

## Indications and Target Psychiatric Conditions
DBT has become the gold-standard treatment for **Borderline Personality Disorder (BPD)** and is highly effective in reducing recurrent suicidal behaviors and non-suicidal self-injury (NSSI). 

Beyond BPD, DBT has proven efficacy across a spectrum of impulsive and emotion-driven disorders:
*   **Substance Use Disorders:** Helps interrupt maladaptive patterns and urges triggered by emotional dysregulation.
*   **Eating Disorders:** Particularly effective for Binge-Eating Disorder (BED) and Bulimia Nervosa, where bingeing and purging are utilized as maladaptive emotion-regulation tools.
*   **Impulse-Control and Aggressive Disorders:** Assists patients in modulating explosive behavioral responses to internal or external stimuli.
*   **Sex Addiction/Compulsivity:** Utilized to manage urges and reduce self-harming sexual behaviors by teaching patients to sit with the underlying painful affects rather than acting out.

## The Four Primary Modes of Treatment
To ensure comprehensive care and skill generalization, a standard DBT program is multimodal and typically includes four distinct components:
1.  **Individual Therapy:** Weekly sessions focusing on enhancing patient motivation, reviewing self-monitoring diary cards, and applying DBT skills to specific past-week challenges.
2.  **Group Skills Training:** Typically a weekly 2-hour group session where patients are taught the core DBT skills (detailed below) in a classroom-like setting. *Note: For adolescents, this often takes the form of a multifamily skills group, requiring parents to learn and practice the skills alongside their teens*.
3.  **Telephone Consultation (Phone Coaching):** Patients have access to their therapist between sessions for "in the moment" coaching. The goal is to help the patient apply skills in real-time crises before engaging in self-destructive behavior.
4.  **Therapist Consultation Team:** A weekly meeting for DBT therapists to provide mutual support, ensure adherence to the treatment model, and prevent clinician burnout when working with highly suicidal populations.

## The Four Core Skill Modules
The curriculum of DBT is divided into four primary skill modules. 

*Funny Mnemonic to remember the 4 modules:* **M**y **E**x **D**rives me **I**nsane!
*(Alternatively, literature sometimes uses the mnemonic **MEOD**)*.
1.  **M**indfulness
2.  **E**motion Regulation
3.  **D**istress Tolerance
4.  **I**nterpersonal Effectiveness

| Skill Module | Description and Philosophy | Clinical Application & Specific Techniques |
| --- | --- | --- |
| **Mindfulness** | A cognitive-behavioral adaptation of Eastern meditation practice and philosophy. It serves as the foundation for all other DBT skills. | • Observation and description of the inner/outer environment <br> • Full participation in the present moment <br> • Non-evaluative, non-judgmental awareness (accepting things as they are). |
| **Distress Tolerance** | Skills to survive crises and tolerate painful emotions when the situation cannot be immediately changed, preventing the patient from making impulsive, self-destructive choices. | • *Radical Acceptance:* Accepting reality and one's current emotional state without fighting it <br> • Self-soothing techniques <br> • Distraction and improving the moment safely. |
| **Emotion Regulation** | Techniques to reduce emotional vulnerability, decrease the frequency of unwanted emotions, and stop impulsive actions triggered by intense feelings. | • Identifying and labeling emotions accurately <br> • Understanding the function of specific emotions <br> • Identifying and challenging emotion-provoking cognitions <br> • Actively increasing positive emotional experiences. |
| **Interpersonal Effectiveness** | Skills similar to assertiveness training and goal-oriented problem-solving, designed to help patients navigate conflict and get their needs met. | • Asking for what one wants clearly <br> • Declining unwanted requests (saying "no") <br> • Negotiating interpersonal conflict while preserving the relationship and one's self-respect. |

## Key Therapeutic Techniques

### Behavioral Chain Analysis
Because DBT views maladaptive actions (like self-harm, substance use, or binge eating) as learned responses to painful affect, **Chain Analysis** is a cornerstone technique used to dismantle these behaviors. 
*   **The Process:** When a target behavior occurs, the therapist and patient painstakingly review the exact sequence of events, emotional responses, and cognitions that led up to and followed the behavior. 
*   **The Goal:** To identify the specific vulnerability factors (e.g., poor sleep, hunger), precipitating antecedent events (triggers), and the consequences that reinforced the behavior. By breaking the chain down, the patient learns exactly *where* to insert a specific DBT skill in the future to break the cycle.

### Diary Cards
Patients use daily diary cards to track their urges (e.g., to self-harm, use drugs, or restrict food), their actual behaviors, and the specific DBT skills they attempted to use that day. This keeps the treatment highly focused and data-driven.

## Limitations and Contraindications
While DBT is highly effective for emotional dysregulation, it has notable limitations for certain complex trauma presentations, particularly **Dissociative Identity Disorder (DID)**. 
*   DBT does not actively focus on the stabilization and management of severe dissociative symptoms, such as dense dissociative amnesia, depersonalization/derealization, or unconscious reenactments. 
*   It does not address the internal coordination and communication among different "self-states" (alter personalities) which is required for the resolution of DID. 
*   *Caveat:* However, the distress tolerance and radical acceptance skills taught in DBT can still be a helpful *adjunctive* framework for DID patients to manage safety and therapy-interfering behaviors during early stabilization phases.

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
