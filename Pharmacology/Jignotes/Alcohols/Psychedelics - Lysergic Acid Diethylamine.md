---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 561
---

# Psychedelics - Lysergic Acid Diethylamine

### Psychedelics: Lysergic Acid Diethylamide (LSD)

Lysergic acid diethylamide (LSD) is a classical, highly potent agent belonging to the class of psychedelic hallucinogens. First synthesized from ergot in 1938 by Dr. Albert Hoffman, it is one of the most commonly recognized drugs of abuse used to intentionally alter perception, mood, and consciousness. 

#### Mechanism of Action
*   **Receptor Interaction:** LSD primarily acts as a potent **partial agonist** at central 5-HT2A receptors.
*   **Pathways Affected:** By interacting with these [[Serotonin#Serotonin Receptors|serotonin receptors]], the drug profoundly alters signal transduction in the [[central nervous system]], specifically impacting the processing of sensory information and cognitive function.

> [!warning] Diagram Alert
> Flowchart illustrating LSD binding to 5-HT2A receptors in the CNS leading to altered sensory perception and synesthesia

#### Clinical and Pharmacological Effects
The primary pharmacological effects of LSD involve extreme alterations in mental function and sensory perception. 
*   **Perceptual Distortions:** The user experiences significant distortion of sights and sounds, often described as highly plastic and colorful changes to the environment.
*   **Hallucinations:** Can manifest as visual, auditory, tactile, or olfactory hallucinations.
*   **Sensory Confusion (Synesthesia):** Sensory modalities may cross over or become confused, causing the user to "see" sounds or "hear" colors.
*   **Cognitive Alterations:** Thought processes frequently become illogical and disconnected, interfering with normal rational decision-making.
*   **Retained Insight:** Interestingly, individuals under the influence of LSD generally retain insight that their sensory disturbances are drug-induced and usually find the experience exhilarating.
*   **Other CNS Effects:** May include mood alterations, sleep disturbances, and anxiety.

#### Adverse Effects and Long-Term Complications

| Category | Description | Characteristics |
| :--- | :--- | :--- |
| **Acute Toxicity** | **Bad Trip** | Highly disturbing hallucinatory experience taking on a menacing quality, often accompanied by severe anxiety, panic, and paranoid delusions. |
| **Pharmacodynamic** | **Tolerance** | Repeated use rapidly produces tolerance due to the **down-regulation** of serotonin receptors. Notably, physical dependence does not typically occur. |
| **Chronic/Delayed** | **Flashbacks** | Episodic visual disturbances resembling prior LSD trips that can occur weeks or months after the last dose. |
| **Psychiatric** | **Hallucinogen persisting perception disorder (HPPD)** | An official diagnostic category featuring false fleeting perceptions in peripheral fields, flashes of color, geometric pseudohallucinations, and positive afterimages. It appears stable and potentially permanent in about half of the cases. |

*Note: HPPD can be precipitated by factors such as stress, fatigue, emergence into a dark environment, marijuana use, antipsychotic agents, and anxiety states.*

#### Management of LSD Toxicity and "Bad Trips"
There are no FDA-approved medications specifically for the treatment of addiction to hallucinogens. Management is primarily symptomatic and supportive.

*   **First-Line Management:** **"Talking down"** by providing reassurance in a calm, quiet environment is highly effective and is the absolute treatment of choice.
*   **Pharmacological Intervention:** For severe agitation or extreme panic, [[Anticonvulsants#Diazepam|diazepam]] (a benzodiazepine) at a dose of 20 mg orally is beneficial to calm the patient.
*   **Absolute Contraindication:** **Antipsychotic medications** must be avoided. Using them to treat LSD intoxication can paradoxically intensify the psychedelic experience and worsen the patient's condition. 

#### Mnemonics for Exam Preparation

**Mnemonic to remember LSD profile: "TRIP"**
*   **T**olerance develops rapidly (via receptor down-regulation)
*   **R**eassurance is the first-line treatment (Talk down)
*   **I**nsight is retained (unlike true primary psychosis)
*   **P**artial agonist at 5-HT2A receptors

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
