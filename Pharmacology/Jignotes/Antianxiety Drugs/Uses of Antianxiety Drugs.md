---
status: pending
tags: []
subject: Pharmacology
topic: Antianxiety Drugs
up: 532
---

# Uses of Antianxiety Drugs

Antianxiety drugs (also known as anxiolytics or minor tranquilizers) are a diverse group of medications primarily used to treat episodes of severe, chronic, or debilitating anxiety. Because many of these agents—most notably the [[benzodiazepines]]—depress the [[central nervous system]] (CNS), they possess additional pharmacological properties that make them clinically valuable for a wide range of medical conditions beyond psychiatric disorders. 

> [!warning] Diagram Alert
> flowchart showing the classification of antianxiety drugs and their corresponding clinical applications

#### 1. Treatment of Anxiety Disorders
The primary indication for anxiolytics is the management of various anxiety disorders.
*   **Acute Anxiety & Panic Attacks:** Benzodiazepines (e.g., [[Barbiturates and Benzodiazepines|Alprazolam]], Lorazepam, [[Anticonvulsants|Diazepam]]) are the drugs of choice for acute anxiety states and panic attacks because of their rapid onset of action. They are also effective for agoraphobia.
*   **Chronic Generalized Anxiety Disorder (GAD):** Buspirone (an azapirone) is useful for the chronic treatment of generalized anxiety disorder. It has a slow onset of action (requiring 3 to 6 weeks for efficacy) but lacks the [[sedation]], hypnosis, and muscle relaxant properties of benzodiazepines, making it highly suitable for long-term therapy without [[drug dependence]].
*   **Long-Term Anxiety Management:** Antidepressants, specifically [[selective serotonin reuptake inhibitors]] (SSRIs) and serotonin-norepinephrine reuptake inhibitors (SNRIs), are considered first-line agents for sustained treatment of panic disorder, social anxiety disorder, post-traumatic stress disorder (PTSD), and obsessive-compulsive disorder (OCD).
*   **Performance Anxiety:** Beta-adrenergic antagonists (e.g., Propranolol) are used to control the peripheral somatic symptoms of anxiety (such as [[tachycardia]], [[Sweating Mechanism|sweating]], palpitations, and tremors) frequently seen in performance anxiety or stage fright.

#### 2. Sleep Disorders (Insomnia)
Because many antianxiety drugs exert a calming effect that progresses to sedation and sleep, they are frequently utilized as hypnotic agents.
*   **Sleep Induction:** Short-acting agents (e.g., Triazolam) are used to decrease sleep latency.
*   **Sleep Maintenance:** Intermediate or long-acting agents (e.g., Flurazepam, Temazepam) are used for patients with frequent nocturnal awakenings.
*   *Note:* Non-benzodiazepine hypnotics (such as Zolpidem, Zaleplon, and Eszopiclone) are often preferred today for insomnia because they cause less distortion of sleep architecture and have a lower risk of rebound insomnia.

#### 3. Seizure Disorders (Anticonvulsant Action)
Benzodiazepines elevate the seizure threshold and prevent the spread of abnormal electrical activity in the brain.
*   **Status Epilepticus:** Intravenous Diazepam or Lorazepam are the drugs of choice for terminating life-threatening [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]].
*   **Febrile Convulsions:** Rectal Diazepam is highly effective for controlling febrile seizures in children.
*   **Adjunctive Therapy:** Oral Clonazepam and Clobazam are used chronically as add-on therapy for certain types of [[epilepsy]], including [[myoclonic seizures]] and Lennox-Gastaut syndrome.

#### 4. Muscle Relaxation
Benzodiazepines act centrally on the spinal cord to depress polysynaptic reflexes, resulting in decreased [[muscle tone]].
*   They are highly useful in the management of chronic muscle spasms, spasticity associated with [[cerebral palsy]], spinal cord injuries, and severe conditions like [[tetanus]].

#### 5. Preanaesthetic Medication and Minor Procedures
Shorter-acting agents are routinely employed in surgical and diagnostic settings to provide conscious sedation.
*   **Procedural Sedation:** Intravenous Midazolam, Diazepam, or Lorazepam are used prior to general anesthesia or for minor invasive procedures (e.g., [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]], [[bronchoscopy]], cardiac catheterization, electroconvulsive therapy, and fracture reduction).
*   **Anterograde Amnesia:** These drugs induce a temporary state of [[anterograde amnesia]], ensuring the patient does not retain traumatic or unpleasant memories of the medical procedure.

#### 6. Alcohol and Substance Withdrawal
Due to pharmacological cross-tolerance, anxiolytics are life-saving in managing the withdrawal phases of CNS depressants.
*   Long-acting benzodiazepines (e.g., Chlordiazepoxide, Diazepam, Clorazepate) are the gold standard for treating acute [[Alcohol Toxicity#Alcohol Withdrawal Syndrome|alcohol withdrawal syndrome]].
*   They safely mitigate withdrawal symptoms and significantly reduce the risk of withdrawal seizures and delirium tremens.

#### 7. Psychiatric Applications
*   **Acute Mania:** Benzodiazepines (like Diazepam) are commonly used as adjuvant therapy for the rapid initial control of acute mania and extreme agitation in [[bipolar disorder]] until primary mood stabilizers (like [[Lithium]]) take full effect.

---

### Summary of Drug Classes and Indications

| Drug Class | Prototype Drugs | Preferred Clinical Indication |
| :--- | :--- | :--- |
| **Benzodiazepines** | Diazepam, Lorazepam, Alprazolam | Acute anxiety states, panic attacks, status epilepticus, alcohol withdrawal, conscious sedation |
| **Azapirones** | Buspirone | Chronic generalized anxiety disorder (GAD) |
| **Antidepressants** | [[Escitalopram]] (SSRI), [[Venlafaxine]] (SNRI) | Long-term therapy for panic disorder, OCD, PTSD, social anxiety |
| **Beta-blockers** | Propranolol | Performance anxiety, somatic autonomic symptoms of anxiety |
| **Nonbenzodiazepine Hypnotics** | Zolpidem, Zaleplon | Insomnia (Sleep induction without daytime hangover) |

---

### 🧠 Mnemonic for Uses of Benzodiazepines
To easily recall the vast clinical applications of Benzodiazepines (the most prominent anxiolytics), use the mnemonic **AC DIAZEPAM**:

*   **A** - **Anxiolytic** (Severe anxiety, Panic)
*   **C** - **Conscious sedation**
*   **D** - **Diagnostic procedures** (Endoscopy, Bronchoscopy)
*   **I** - **Insomnia**
*   **A** - **Alcohol withdrawal**
*   **Z** - **Zzz... (Hypnotic)**
*   **E** - **Epilepsy** (Status epilepticus)
*   **P** - **Preanaesthetic medication**
*   **A** - **Amnesia** (Anterograde)
*   **M** - **Muscle relaxant**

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
