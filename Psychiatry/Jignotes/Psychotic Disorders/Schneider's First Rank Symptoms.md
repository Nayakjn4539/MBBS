---
status: pending
tags: []
subject: Psychiatry
topic: Psychotic Disorders
up: 22
---

# Schneider's First Rank Symptoms

# Schneider's First Rank Symptoms (SFRS)

Kurt Schneider, a German psychiatrist, identified a set of characteristic psychotic symptoms in 1959 that he believed were highly suggestive of a schizophrenia diagnosis. These 11 clinical features, collectively known as Schneider's First Rank Symptoms (SFRS), represent a profound disruption in the boundary between the self and the external world. 

While historically considered the hallmark of schizophrenia, it is now understood that they are not pathognomonic and can occasionally be seen in other severe psychotic or mood disorders. 

### The "3-3-3-1-1" Mnemonic for SFRS
To easily remember the 11 SFRS for exams, group them into the **3-3-3-1-1** structural breakdown:
*   **3** Auditory Hallucinations
*   **3** Thought Phenomena (Loss of ego boundaries)
*   **3** Made Phenomena (Delusions of control)
*   **1** Somatic Passivity
*   **1** Delusional Perception

---

### Detailed Breakdown of the 11 First Rank Symptoms

#### 1. The Three Auditory Hallucinations
These are not just any auditory hallucinations; they have specific, characteristic features where the patient hears voices relating directly to their own thoughts or actions.

1.  **Audible Thoughts (*Thought Echo* or *Écho de la pensée* / *Sonorization*):** The patient hears their own thoughts spoken aloud by a hallucinatory voice immediately after or as they are thinking them.
2.  **Voices Heard Arguing or Discussing:** The patient hears two or more hallucinatory voices discussing or arguing about the patient in the third person (e.g., "He is a bad person," "No, he is not"). 
3.  **Voices Commenting on One's Actions:** The patient hears a voice giving a continuous running commentary on their ongoing behavior or actions as they are performing them.

#### 2. The Three Thought Phenomena (Loss of Ego Boundaries)
These symptoms represent a breakdown in the patient's internal mental privacy. The patient feels their mind is entirely permeable and accessible to the outside world.

4.  **Thought Insertion:** The bizarre experience and belief that one's own thoughts are not their own, but have been imposed or inserted into their passive mind by some external force or agency.
5.  **Thought Withdrawal:** The experience that one's thoughts are suddenly ceasing because they are being actively removed or extracted from their mind by an external force.
6.  **Thought Broadcasting (*Thought Diffusion*):** The terrifying sensation that one's thoughts are escaping the confines of their own head and are being broadcasted, telepathed, or experienced by others around them.

#### 3. The Three "Made" Phenomena (Delusions of Control)
Often grouped under delusions of control, the patient experiences their own internal states or actions as being hijacked and directed by an external agent.

7.  **'Made' Affect (*Made Feelings*):** The patient experiences emotions or feelings that do not feel like their own, believing they are being imposed upon them by an external force.
8.  **'Made' Impulses:** The patient experiences a sudden, powerful drive or impulse to perform an action, firmly believing the impulse was implanted by an external agent rather than arising from their own desires.
9.  **'Made' Volition (*Made Acts*):** The patient's actual voluntary actions and motor behaviors are experienced as being completely controlled and executed by an external force, making them feel like a passive participant or a remote-controlled puppet.

#### 4. The One Somatic Phenomenon
10. **Somatic Passivity:** The patient experiences bizarre bodily sensations, particularly sensory symptoms, and is delusionally convinced that these physical sensations are being imposed on their body by an external force or agency (e.g., feeling electricity shooting through their limbs and believing a government agency is targeting them with a machine).

#### 5. The One Delusional Phenomenon
11. **Delusional Perception:** A truly unique two-stage phenomenon. First, the patient experiences a normal, everyday sensory perception. Second, they immediately attach a highly private, illogical, and delusional meaning to it. *Example: A patient sees a traffic light turn red (normal perception) and instantly knows with absolute certainty that this means they are the chosen savior of the world (delusional interpretation).*

---

### Diagnostic Significance and Modern Context

The presence and diagnostic weight of SFRS have evolved significantly over the years across different diagnostic manuals. 

#### SFRS in Modern Diagnostic Manuals (Table)

| Diagnostic System | Role and Significance of SFRS |
| :--- | :--- |
| **Historical Significance** | <ul><li>Considered the absolute core hallmarks of Schizophrenia for decades.</li><br><li>The presence of even one SFRS in the absence of organic brain disease strongly suggested Schizophrenia.</li></ul> |
| **ICD-10** | <ul><li>Heavily relies on SFRS for the diagnosis of Schizophrenia.</li><br><li>Requires a minimum of one very clear symptom from a group that directly mirrors SFRS (thought echo/insertion/withdrawal/broadcasting, delusions of control/passivity, delusional perception, or commenting/discussing voices) present for at least 1 month.</li></ul> |
| **DSM-5 TR & ICD-11** | <ul><li>**Major Shift:** Both modern systems have officially eliminated the special diagnostic importance of Schneiderian first-rank symptoms.</li><br><li>Delusions are now treated equally towards the diagnosis of schizophrenia, regardless of their content (whether they are bizarre, first-rank, or non-bizarre).</li><br><li>Bizarre delusions and specific voices no longer hold pathognomonic status due to a lack of predictive validity and poor interrater reliability.</li></ul> |

*Sources:,,,*

### Important Differential Diagnosis Considerations
*   **Organic Delusional Disorders:** SFRS are usually *absent* in organic delusional disorders (e.g., psychoses secondary to medical conditions or substance-induced), which helps differentiate them from primary Schizophrenia.
*   **Severe Mood Disorders:** Patients with Severe Depression or Bipolar Mania with psychotic features can occasionally present with SFRS. In these cases, the psychotic features only appear concurrently with severe mood episodes.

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
