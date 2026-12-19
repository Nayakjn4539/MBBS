---
status: pending
tags: []
subject: Pharmacology
topic: Antianxiety Drugs
up: 531
---

# Adverse effects of Antianxiety Drugs

### Antianxiety Drugs (Anxiolytics): Adverse Effects

Antianxiety drugs, also known as **anxiolytics**, belong to different pharmacological classes, each possessing a distinct adverse effect profile. The primary classes include [[Benzodiazepines]], Buspirone, Antidepressants, and Beta-blockers.

#### 1. Benzodiazepines (e.g., [[Anticonvulsants|Diazepam]], [[Barbiturates and Benzodiazepines|Alprazolam]], Lorazepam)
Benzodiazepines (BZDs) are widely used for acute anxiety but carry a risk of significant systemic and cognitive side effects.

*   **Central Nervous System (CNS) Depression:**
    *   **Sedation and Drowsiness:** The most common side effect, which can interfere with daily activities.
    *   **Psychomotor Impairment:** Prolongation of reaction time and decreased alertness. Patients should be strictly warned against driving or operating heavy machinery.
    *   **Ataxia and Motor Incoordination:** Increased risk of falls, particularly in elderly patients.
    *   **Cognitive Impairment:** Confusion, disorientation, and **[[anterograde amnesia]]** (inability to form new memories, which can be both an adverse effect and a sought-after effect in preanesthetic medication).
*   **Paradoxical Effects:**
    *   Occasionally, instead of calming the patient, BZDs can cause paradoxical excitement, restlessness, euphoria, hallucinations, bizarre uninhibited behavior, hostility, and rage.
*   **Sleep-Related Behaviors:**
    *   "Hangover" effect the next morning (more common with long-acting agents like flurazepam).
    *   Abnormal sleep behaviors, such as sleepwalking and sleep-driving, with no memory of the events.
    *   Rebound insomnia upon abrupt discontinuation.
*   **Dependence and Withdrawal:**
    *   Prolonged use can lead to psychological and physical dependence.
    *   **Withdrawal syndrome:** Abrupt cessation can precipitate anxiety, insomnia, muscle tension, and in severe cases, [[seizures]] and delirium.
*   **Other Effects:**
    *   Weakness, blurred vision, dry mouth, and [[urinary incontinence]].
    *   **Drug Interactions:** Profound and potentially fatal potentiation of CNS and respiratory depression when combined with alcohol, opioids, or other sedative-hypnotics.
    *   **Pregnancy/Neonatal Effects:** High doses taken near term or during labor can cause hypothermia, [[Lower Motor Neurons|hypotonia]] (floppy infant syndrome), and mild respiratory depression in the neonate.

> **Mnemonic for Benzodiazepine Adverse Effects:** **SAD**
> **S**edation / Sleep behaviors
> **A**taxia / Amnesia (Anterograde)
> **D**ependence / Drug interactions (Alcohol)

#### 2. Buspirone (Azapirone Class)
Buspirone is a nonbenzodiazepine partial agonist at **5-HT1A receptors** used for chronic generalized anxiety disorder.

*   **Common Adverse Effects:**
    *   Headache, dizziness, nervousness, nausea, and light-headedness.
*   **Advantages over BZDs:**
    *   It **lacks** significant sedation, hypnosis, and general CNS depression.
    *   Causes minimal psychomotor and cognitive dysfunction.
    *   Devoid of physical dependence and drug abuse liability.
    *   Does not potentiate the CNS depressant effects of alcohol.

#### 3. Antidepressants 
Various antidepressants are considered first-line agents for chronic anxiety disorders (e.g., generalized anxiety disorder, panic disorder, PTSD).

*   **[[Selective Serotonin Reuptake Inhibitors]] (SSRIs) and Serotonin-Norepinephrine Reuptake Inhibitors (SNRIs):**
    *   **Transient Activation:** Initial worsening of anxiety, agitation, or insomnia (often mitigated by co-prescribing a BZD for the first few weeks).
    *   **Gastrointestinal Effects:** Nausea, vomiting, and loose stools.
    *   **Sexual Dysfunction:** Erectile dysfunction, delayed ejaculation, and anorgasmia.
    *   **Severe Toxicity:** Risk of life-threatening **Serotonin syndrome** if combined with Monoamine Oxidase Inhibitors (MAOIs).
*   **Antidepressant Drugs (TCAs):**
    *   Anticholinergic effects (dry mouth, [[constipation]], urinary retention, blurred vision).
    *   Orthostatic hypotension, sedation, weight gain, and risk of cardiac [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Monoamine Oxidase Inhibitors (MAOIs):**
    *   Postural hypotension, dizziness, and weight gain.
    *   **Hypertensive crisis** ("cheese reaction") if taken with tyramine-rich foods.

#### 4. Beta-Adrenergic Antagonists (e.g., Propranolol)
Used primarily for situational or performance anxiety (stage fright) to blunt peripheral sympathetic symptoms (tremors, palpitations, sweating).

*   **Cardiovascular Effects:** Hypotension and symptomatic [[bradycardia]].
*   **Respiratory Effects:** Can precipitate bronchospasm (contraindicated in asthmatics).
*   **CNS Effects:** Highly lipid-soluble agents like propranolol can cross the blood-brain barrier, causing insomnia, nightmares, and depression.
*   **Metabolic Effects:** Can mask the symptoms of [[Hypoglycemia in neonate|hypoglycemia]] in diabetic patients.

#### 5. Sedative Antihistamines (e.g., Hydroxyzine)
Used occasionally due to their mild anxiolytic properties.

*   **Adverse Effects:** Profound sedation and drowsiness severely limit their daytime usefulness. They also exhibit significant anticholinergic effects like dry mouth and blurred vision.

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
