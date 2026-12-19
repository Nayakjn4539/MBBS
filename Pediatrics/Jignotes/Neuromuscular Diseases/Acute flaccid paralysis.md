---
status: pending
tags: []
subject: Pediatrics
topic: Neuromuscular Diseases
up: 427
---

# Acute flaccid paralysis

### Definition and Concept
Acute flaccid paralysis (AFP) is defined as a clinical syndrome characterized by the rapid onset of weakness and floppiness, progressing to maximum severity within several days to 2 weeks, in any part of the body. The term 'flaccid' refers to the absence of spasticity or other upper motor neuron signs. 

For the purposes of the Global Polio Eradication Initiative, AFP is defined as any case of flaccid weakness in a child less than 15 years of age, or any paralytic illness at any age when [[poliomyelitis]] is suspected.

### Etiology and Differential Diagnosis
The causes of acute flaccid paralysis localize to different parts of the motor pathway. 

**Mnemonic for anatomical causes:** **M**uscles **N**eed **N**erve **A**ction **S**moothly
*   **M**uscle disorders
*   **N**euromuscular junction disorders
*   **N**europathies
*   **A**nterior horn cell disorders
*   **S**pinal cord disease

Based on these anatomical sites, the differential diagnoses include:
*   **Muscle disorders**: Inflammatory myopathy, periodic paralysis, [[hypokalemia]], and local infections.
*   **Neuromuscular junction disorders**: [[Myasthenia gravis]], botulism, and Eaton-Lambert syndrome.
*   **Neuropathies**: [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]] (GBS), traumatic neuritis, post-diphtheric neuropathy, [[porphyria]], [[vasculitis]], and [[Facial Nerve|Bell's palsy]].
*   **Anterior horn cell disorders**: Poliomyelitis and non-polio enteroviruses.
*   **Spinal cord disease**: Transverse myelitis, spinal cord compression, and spinal trauma.

### Differentiating Common Causes of AFP
Careful clinical examination and neuroimaging help distinguish the major causes of AFP. 

| Feature | Poliomyelitis | Guillain-Barré syndrome | Transverse myelitis | Traumatic neuritis |
| :--- | :--- | :--- | :--- | :--- |
| **Fever** | Present; may be biphasic | May have a prodromal illness | May have a prodromal illness | Absent |
| **Symmetry** | Asymmetric | Symmetrical | Symmetrical | Asymmetric |
| **Sensations** | Intact; may have diffuse myalgias | Variable | Impaired below the level of the lesion | Impaired in the distribution of the affected nerve |
| **MRI spine** | Usually normal | Usually normal | Characteristic changes | Normal |

> [!warning] Diagram Alert
> Flowchart demonstrating the diagnostic algorithm for acute flaccid paralysis based on symmetrical versus asymmetrical weakness and sensory involvement

### Acute Flaccid Paralysis (AFP) Surveillance
AFP surveillance underpins the polio eradication initiative and is the primary strategy to screen for circulating wild poliovirus in the post-polio eradication era. 

*   **Reporting**: All patients developing AFP within the last 6 months must be reported to the Surveillance Medical Officer of the [[World Health Organization#World Health Organization|World Health Organization]].
*   **Case Investigation**: Cases are immediately investigated within 48 hours of notification. The investigator verifies the history, conducts a clinical examination, and initiates an outbreak investigation in the community.
*   **Stool specimen Collection**:
    *   Two stool specimens must be collected ideally within 14 days of the onset of paralysis.
    *   Specimens should be collected at least 24 hours apart.
    *   Each specimen should weigh approximately 8 g (the size of an adult thumb) and be kept in a clean, dry screw-capped container.
    *   Voided stool is preferred; alternatively, digital extraction or rectal tubes can be used if necessary. Enemas or purgatives are not recommended.
    *   Specimens must be transported in a strict 'cold chain' to the laboratory.
*   **Laboratory Analysis**:
    *   **Human rhabdomyosarcoma (RD) cell lines**: Favor the growth of all enteroviruses.
    *   **L20B cell lines**: Favor the growth of only polioviruses. If cytopathic effects appear here, neutralization tests and intratypic differentiation are performed to determine if the virus is wild or a vaccine poliovirus.
*   **Follow-up**: A 60-day follow-up clinical examination is required to check for residual weakness or paralysis.
*   **Surveillance Quality**: The non-polio AFP rate is an indicator of surveillance sensitivity, which should be $\ge 1:100,000$ children aged <15 years per year.

### Principles of Management
*   **Supportive Care**: In acute phases (such as in poliomyelitis), treatment is strictly supportive, emphasizing complete bed rest and proper positioning of the affected limbs to prevent contractures.
*   **Avoid Aggravating Factors**: Intramuscular injections and massages are strictly contraindicated during the acute paralytic phase.
*   **Rehabilitation**: Physiotherapy, passive range-of-motion exercises, and the use of an orthosis are crucial during the recovery phase to manage post-polio residual paralysis and prevent deformities (like pes cavus or scoliosis). 
*   **Immunization**: Prevention of polio-induced AFP is achieved by active immunization with the oral polio vaccine (OPV) and conducting community-wide outbreak response immunization for children aged 0–5 years whenever a case is detected.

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
