---
status: pending
tags: []
subject: Pediatrics
topic: Cns Diseases
up: 423
---

# Myoclonus

### Definition and Clinical Characteristics

Myoclonus consists of sudden, brief, jerky, and involuntary movements that can be focal, multifocal, or generalized. 
*   **Nature of movements:** The contractions are shock-like, irregular, and often arrhythmic.
*   **Stereotypy:** Generalized myoclonus is characteristically non-stereotyped.
*   **State of consciousness:** It is more common when the patient is awake, but it may not disappear completely during sleep.
*   **Voluntary control:** These abnormal movements cannot be voluntarily suppressed.
*   **Distribution:** It predominantly affects the eyelids, facial muscles, neck muscles, and the upper limbs more than the lower limbs. 

Severe muscular contractions can be violent enough to throw a child to the ground, causing injuries, or making them drop objects they are holding.

### Differentiating Myoclonus from Clonic Movements
It is important to clinically distinguish myoclonus from clonic seizures:
*   **Frequency:** Myoclonic jerks have an increased frequency of jerks compared to clonic movements.
*   **Return Phase:** There is no slow return phase in myoclonus.
*   **Muscle Groups:** Myoclonus more commonly involves the flexor muscle groups.

---

### Etiology and Pathophysiology

Myoclonus can occur in isolation, as part of a specific myoclonic epilepsy syndrome, or as a symptom of broader systemic disorders and CNS disorders. 

**Key Causes Include:**
*   Degenerative diseases
*   Metabolic diseases (e.g., [[inborn errors of metabolism]])
*   CNS infections and post-infectious states
*   Toxic encephalopathies

---

### Important Clinical Syndromes Associated with Myoclonus

#### 1. Essential Myoclonus
*   **Onset:** Typically presents in the first or second decade of life.
*   **Triggers:** Occurs chiefly during action or physical stress.
*   **Distribution:** Involves the face, trunk, or proximal muscles.
*   **Investigations:** [[Electroencephalogram]] (EEG) and neuroimaging are completely normal.
*   **Treatment:** Shows good clinical response to nitrazepam or clonazepam.

#### 2. Epileptic Myoclonus (Myoclonic Seizures)
*   **Presentation:** Occurs as the sole manifestation of [[epilepsy]] or in children who also suffer from generalized tonic-clonic seizures (grand mal).
*   **EEG Findings:** Interictal or ictal recordings frequently show atypical slow spike-and-wave discharges or polyspike discharges, which may be asymmetrical. In infants, it may present with a burst suppression pattern, focal sharp waves, or hypsarrhythmia.

#### 3. Juvenile Myoclonic Epilepsy
*   **Onset:** Presents in adolescents.
*   **Presentation:** Characterized by early morning myoclonus and [[tonic-clonic seizures]] that are frequently triggered by late nights, sleep deprivation, or alcohol excess.
*   **EEG Findings:** Brief bursts of polyspikes strongly associated with photosensitivity.

#### 4. Benign Neonatal Sleep Myoclonus
*   **Onset:** Usually seen in the first week of life in an otherwise completely healthy infant.
*   **Presentation:** Bursts of myoclonic movements or clonic movements that occur *strictly* during quiet sleep. 
*   **Key Diagnostic Feature:** The jerking movements completely disappear the moment the neonate is awakened.
*   **Prognosis and Management:** Does not require any [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]]. It subsides spontaneously in 2 to 3 months, and the neurodevelopmental outcome is entirely normal.

#### 5. Opsoclonus Myoclonus Ataxia Syndrome
*   **Onset:** Typically occurs between 1 month and 4 years of age.
*   **Clinical Triad:** 
    1.  Chaotic, multi-directional eye movements (opsoclonus) which persist even during sleep.
    2.  Myoclonus.
    3.  Ataxia and [[Urea Cycle|encephalopathy]] (manifesting as severe irritability or personality change).
*   **Etiology:** Highly associated with an occult [[neuroblastoma]], which is found in up to half of the cases. It generally follows a relapsing and remitting clinical course.

---

### Diagnostic Evaluation

*   **Electroencephalogram (EEG):** The most critical investigation to differentiate epileptic myoclonus (which shows epileptiform discharges) from non-epileptic forms.
*   **Neuroimaging:** MRI of the brain is indicated to evaluate for structural CNS lesions, neuronal migration disorders, or neurodegenerative disorders.
*   **Metabolic and Systemic Screening:** Blood glucose, calcium, electrolytes, and metabolic workup if an underlying inborn error of metabolism is suspected.
*   **Oncology Workup:** Evaluation for neuroblastoma (e.g., urinary catecholamines, MIBG scan) is mandatory if opsoclonus myoclonus ataxia syndrome is suspected.

> [!warning] Diagram Alert
> Flowchart differentiating epileptic from non-epileptic causes of myoclonus based on EEG findings and clinical presentation, leading to specific syndrome diagnosis

---

### Pharmacological Management

| Myoclonus Type | First-Line Agents | Alternative / Second-Line Agents |
| :--- | :--- | :--- |
| **Essential Myoclonus** | Clonazepam or Nitrazepam | - |
| **Myoclonic Seizures** | [[Sodium valproate]] | [[Levetiracetam]], [[Topiramate]], [[Zonisamide]] |
| **Benign Neonatal Sleep Myoclonus** | Observation only; Reassurance | - |

*Note: The choice of antiepileptic drugs must be tailored to the specific epilepsy syndrome and the patient's overall clinical profile.*

---

### Mnemonic for Clinical Features

**S-H-O-C-K**
*   **S**udden, brief, shock-like jerks
*   **H**aphazard (irregular and non-stereotyped)
*   **O**ccurs primarily while awake (but can persist in sleep)
*   **C**annot be voluntarily suppressed
*   **K**inetic involvement (face, trunk, and upper limbs are heavily affected)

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
