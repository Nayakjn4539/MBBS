---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 176
---

# Spectrum of Substance Use

The progression of substance use is not a binary state of "addicted" versus "sober." It exists on a dynamic continuum ranging from complete abstinence to severe, life-threatening dependence. Understanding this spectrum is crucial for accurately assessing a patient's risk level, implementing appropriate interventions, and understanding the progression of substance-related psychopathology.

## The Continuum of Use 

Substance use progresses through several distinct stages, varying in clinical presentation and psychosocial impact. 

*   **Teetotaler (Abstinence):** A person who does not consume the substance at all.
*   **Experimental Use:** The initial stage where an individual tries a substance, usually driven by curiosity or peer pressure. 
*   **Recreational / Social Use:** Regular or occasional use of a substance for its pleasurable effects (e.g., euphoria, relaxation) without any visible functional impairment or significant negative consequences.
*   **Hazardous Use:** A pattern of use that increases the *potential* or *risk* of harmful physical or mental consequences, though no actual harm has yet occurred. An example is binge drinking on weekends that risks accidents but hasn't resulted in one.
*   **Harmful Use (Abuse):** The stage where *actual harm* occurs. The individual continues to use the substance despite experiencing clear physical damage (e.g., hepatitis from IV drug use, liver cirrhosis) or psychological harm (e.g., substance-induced depressive episodes), or adverse social consequences. In this stage, patients often use the substance to cope with stressors or just to "feel normal".
*   **Dependence (Severe Substance Use Disorder):** The most severe end of the spectrum. It is characterized by physiological neuroadaptation (tolerance and withdrawal), a total loss of control over consumption, intense craving, and the substance becoming the absolute central priority in the person's life (salience). 

## Core Pathological Concepts

To master the spectrum, you must be completely fluent in the clinical terminology used to describe the physiological and behavioral phenomena of substance use.

### 1. Acute Intoxication
A transient, reversible condition following the administration of a psychoactive substance. It results in immediate, dose-dependent disturbances in the level of consciousness, cognition, perception, affect, or behavior. Symptoms of intoxication do not always reflect the primary mechanism of the drug; for instance, alcohol (a depressant) can initially cause behavioral disinhibition and apparent stimulation at lower doses.

### 2. Tolerance vs. Sensitization
*   **Tolerance:** A state of neuroadaptation where markedly increased doses of the substance are required to achieve the effects originally produced by lower doses. Alternatively, it is experiencing a markedly diminished effect with continued use of the same amount of the substance.
*   **Reverse Tolerance (Sensitization):** A fascinating and dangerous phenomenon where a *smaller* amount of the substance produces an *enormous* or exaggerated effect. This is notably seen with chronic cocaine or stimulant use, where users may become sensitized to the convulsant or psychotic effects of the drug over time.

### 3. Withdrawal State
A substance-specific cluster of time-limited symptoms (often the exact physiological opposite of the intoxication symptoms) that occur when an individual abruptly ceases or significantly reduces heavy, prolonged substance use. The patient quickly learns that these highly aversive symptoms can be immediately relieved by further substance use, creating a vicious cycle of negative reinforcement. Withdrawal can be uncomplicated or complicated by severe medical emergencies (e.g., delirium, seizures).

---

## The "3 C's" of Addiction 
*A highly effective clinical mnemonic to remember the core hallmarks of severe substance use disorders.*

*   **C** - **Control** (Loss of it): Difficulty stopping or cutting down despite repeated efforts.
*   **C** - **Craving**: An intense, overpowering subjective urge or desire to use the substance.
*   **C** - **Consequences** (Negative): Continued use despite accumulating physical, mental, social, and legal harm.

---

## Diagnostic Evolution: DSM-IV vs. DSM-5 vs. ICD-11

The way psychiatry classifies the spectrum of substance use has evolved significantly to better capture its continuous nature.

### The Shift to "Substance Use Disorder" (DSM-5)
Historically, the DSM-IV created a strict, binary division between "Substance Abuse" and "Substance Dependence". 
The DSM-5 completely merged these two categories into a single, continuous diagnosis: **Substance Use Disorder (SUD)**. 

The DSM-5 established **11 criteria** for SUD, removing the old criterion for "recurrent legal problems" and adding a new criterion for "craving". To remember these 11 criteria for your exams, group them into the **Four Core Domains (Mnemonic: I S.L.I.P. R.I.P)**:

1. **I**mpaired Control
2. **S**ocial **I**mpairment
3. **R**isky Use
4. **P**harmacological Properties

| Core Domain | DSM-5 Criteria (Any 2+ within 12 months = SUD) |
| :--- | :--- |
| **Impaired Control** | <ul><li>Taking the substance in larger amounts or over a longer period than intended.</li><li>Persistent desire or unsuccessful efforts to cut down or control use.</li><li>Spending a great deal of time obtaining, using, or recovering from the substance.</li><li>**Craving**, or a strong desire or urge to use.</li></ul> |
| **Social Impairment** | <ul><li>Recurrent use resulting in a failure to fulfill major role obligations at work, school, or home.</li><li>Continued use despite persistent or recurrent social or interpersonal problems caused or exacerbated by its effects.</li><li>Important social, occupational, or recreational activities are given up or reduced.</li></ul> |
| **Risky Use** | <ul><li>Recurrent use in situations where it is physically hazardous (e.g., driving).</li><li>Continued use despite knowledge of having a persistent/recurrent physical or psychological problem likely caused or exacerbated by the substance.</li></ul> |
| **Pharmacological** | <ul><li>**Tolerance** (need for increased amounts or diminished effect).</li><li>**Withdrawal** (characteristic syndrome or taking the substance to relieve withdrawal).</li></ul> |

*(Note: Tolerance and withdrawal do not count toward the diagnosis if the patient is taking a prescribed medication under appropriate medical supervision.)*

### Measuring Severity (DSM-5)
Instead of categorical labels, DSM-5 uses a dimensional approach based on the *number* of criteria met. 
*   **Mild:** 2 to 3 criteria.
*   **Moderate:** 4 to 5 criteria.
*   **Severe:** 6 or more criteria.

### Course Specifiers
*   **Early Remission:** No criteria met (except craving) for at least 3 months, but less than 12 months.
*   **Sustained Remission:** No criteria met (except craving) for 12 months or longer.
*   **On Maintenance Therapy:** Used if the patient is taking a prescribed agonist (e.g., methadone, buprenorphine) or antagonist.
*   **In a Controlled Environment:** Used if the individual is in a restricted access setting (e.g., jail, locked hospital unit).

### ICD-11 Perspective
While DSM-5 uses the overarching "Substance Use Disorder", the ICD-11 (World Health Organization) maintains distinct conceptual categories to describe the spectrum. ICD-11 continues to differentiate between:
*   **Hazardous Use:** Increasing the risk of harm.
*   **Harmful Pattern of Use:** Has caused actual, clinically significant damage to physical or mental health.
*   **Dependence Syndrome:** The severe end of the spectrum emphasizing the physiological neuroadaptation and compulsion.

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
