---
status: pending
tags: []
subject: Pediatrics
topic: Cns Diseases
up: 419
---

# Acuterecurrent Ataxia

### Acute and Recurrent Ataxia

Ataxia refers to the disturbance of fine control of posture and movement. It is primarily caused by dysfunction of the [[cerebellum]] and its input tracts from the frontal lobes and the posterior columns of the spinal cord. Patients typically present with a wide-based, lurching, and staggering ataxic gait. 

> [!warning] Diagram Alert
> flowchart showing the diagnostic approach and differentiation of acute versus chronic/progressive ataxia in children

#### Infectious and Post-infectious Causes
*   **Acute postinfectious cerebellitis**: 
    *   This is the most common cause of acute ataxia in children, typically affecting the 2 to 7 years age group. 
    *   It frequently follows a viral illness, most notably a varicella infection.
    *   The onset is sudden, with severity peaking immediately. It can range from mild unsteadiness to a complete inability to stand. 
    *   Recovery is spontaneous over 3 to 20 weeks, requiring no specific treatment.
*   **Brainstem encephalitis**: 
    *   Presents with ataxia accompanied by cranial nerve palsies.
    *   Investigations often reveal a CSF pleocytosis and abnormal brainstem auditory evoked potentials.

#### Immune-Mediated and Demyelinating Disorders
*   **Acute disseminated encephalomyelitis (ADEM)**: 
    *   A parainfectious disorder that presents with a monophasic course.
    *   Clinical features include ataxia, long tract signs, [[seizures]], and a characteristic [[Urea Cycle|encephalopathy]].
*   **Miller-Fisher syndrome**: 
    *   Considered a clinical variant of Guillain-Barre syndrome. 
    *   *Mnemonic for Miller-Fisher Triad:* **AOA** - **A**taxia, **O**phthalmoplegia, **A**reflexia. 
    *   [[Cerebrospinal fluid]] findings are identical to those in Guillain-Barre syndrome (albuminocytologic dissociation). It is self-limiting with complete recovery generally seen within 6 months.
*   **[[Multiple sclerosis]]**: 
    *   Presents early (before 6 years of age) in 3-5% of cases, with a female predominance. 
    *   Characterized by a polyphasic (relapsing-remitting) course affecting noncontiguous areas of the nervous system. 
    *   Initial features often include ataxia, [[optic neuritis]], transverse myelitis, and seizures. 
    *   Investigations: CSF oligoclonal bands are present. Brain MRI typically demonstrates three or more white matter lesions (often perpendicular to the [[corpus callosum]]).

#### Neoplastic and Paraneoplastic Causes
*   **Brain tumors**: 
    *   Progressive ataxia in a previously well child should always raise the suspicion of an intracranial mass, especially posterior fossa tumors like cerebellar astrocytoma, [[medulloblastoma]], and brainstem glioma. 
    *   Symptoms often include features of raised intracranial pressure such as headache, vomiting, and [[papilledema]].
*   **Opsoclonus myoclonus ataxia syndrome**: 
    *   Characterized by chaotic, conjugate eye movements (opsoclonus) that persist even during sleep, along with [[myoclonus]], ataxia, and encephalopathy (irritability or personality changes).
    *   Peak age is 1 month to 4 years.
    *   Careful investigation is mandatory because approximately 50% of cases are associated with an occult neuroblastoma.

#### Migraine and Migraine Variants
*   **Basilar migraine**: 
    *   Most commonly seen in adolescent girls. 
    *   Presents with recurrent episodes of gait ataxia, visual loss, [[vertigo]], paresthesias, and [[tinnitus]].
    *   These aura-like symptoms are followed by a severe, throbbing occipital headache.
*   **Benign paroxysmal vertigo**: 
    *   A recognized migraine variant seen primarily in infants and preschool children.
    *   Manifests as recurrent, brief attacks (lasting a few minutes) of vertigo, pallor, [[nystagmus]], and fright.
    *   Consciousness is fully maintained during the attack. It is self-limiting but may evolve into typical migraines later in life.

#### Metabolic and Genetic Causes
These disorders typically present with intermittent ataxia and lethargy or altered consciousness precipitated by periods of physiological stress or intercurrent infections.

*   **Inborn Errors of Metabolism**:
    *   **Hartnup disease**: A defect in amino acid transport; clinical clues include a characteristic pellagrous skin rash.
    *   **[[Maple syrup urine disease]] (MSUD)**: A defect in branched-chain amino acid metabolism; typically associated with [[metabolic acidosis]] and a characteristic urine odor.
    *   **Pyruvate dehydrogenase deficiency**: A mitochondrial dysfunction disorder; diagnostically suggested by an increased pyruvate to lactate ratio in the blood.
*   **Episodic ataxias (EA)**: Autosomal dominant disorders caused by ion channel mutations.
    *   **EA Type 1**: Mutation in the potassium channel gene (KCNA1). Attacks last 10 minutes to 6 hours, start around 5-7 years of age, and are associated with facial and limb myokymia.
    *   **EA Type 2**: Mutation in the voltage-dependent calcium channel gene (CACNA1A). Attacks last from 1 hour to a full day, start in school age, and feature vertigo, jerk nystagmus, and vomiting. 
    *   *Treatment:* [[Acetazolamide]] is commonly used for both, with [[carbamazepine]] and valproic acid as alternatives for EA1.

#### Psychogenic Causes
*   **Conversion reaction (Hysterical ataxia)**: 
    *   Relatively common in older girls as a subconscious mechanism to handle emotional stress. 
    *   Presentation is highly characteristic: the child has no difficulty sitting normally, but upon standing exhibits severe swaying from the waist, lurching, and staggering. 
    *   Diagnosis relies on careful clinical observation indicating no true organic deficit.

### Anatomical Localization of Ataxia
| Feature | Cerebellar Ataxia | Sensory Ataxia | Vestibular Ataxia |
| :--- | :--- | :--- | :--- |
| **Type of Ataxia** | Limb or truncal | Limb | Truncal |
| **Dysarthria** | Present | Absent | Absent |
| **Nystagmus** | Present | Absent | Present |
| **Vertigo** | Absent | Absent | Present |
| **Hypotonia** | Present | Absent | Absent |
| **Deep tendon reflexes** | Pendular | Absent | Normal |
| **Romberg sign** | Absent | Present | Absent |
| **Vibration & Position Sense** | Normal | Decreased | Normal |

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
