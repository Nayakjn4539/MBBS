---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 37
---

# Stuttering

### Stuttering (Stammering)

Stuttering, also commonly referred to as stammering, is a form of speech dysfluency characterized by abnormal hesitation or the spasmodic repetition of certain syllables along with prolonged interruptions or pauses during speech. 

#### Pathophysiology and Clinical Characteristics
*   **Mechanism:** The difficulty primarily occurs when pronouncing initial consonants, which is caused by the spasm of the lingual muscles and palatal muscles.
*   **Negative Associations:** It is crucial to note that stuttering is usually *not* associated with structural orofacial anomalies such as tongue tie ([[ankyloglossia]]) or adenotonsillar hypertrophy.

#### Epidemiology
*   **Prevalence:** It affects up to 5% of children.
*   **Age of Onset:** Typically presents between 2 and 5 years of age.

#### Classification
Stuttering is broadly classified into two main types based on the underlying etiology and onset:

1.  **Developmental Stuttering**
    *   This is the most common pattern of the disorder.
    *   It usually appears at 3 to 4 years of age.
    *   It presents as inappropriate stuttering that does not match the child's expected level of language development.
2.  **Acquired Stuttering**
    *   This is a relatively uncommon presentation in the pediatric age group.
    *   It usually occurs secondary to an acute emotional trauma or an underlying neurological illness.

#### Clinical Course and Complications
*   **Natural History:** Mild forms of dysfluency in early childhood often improve and show spontaneous resolution. 
*   **Complications of Delayed Care:** If persistent stammering is left untreated and intervention is delayed, it is strongly associated with the continuation of the defect into adulthood and significant psychosocial morbidity.

#### Management and Treatment Approach
The management of a child with stuttering heavily relies on the age of the patient and the persistence of the symptoms.

| Clinical Scenario | Management Strategy |
| :--- | :--- |
| **Children between 2 to 5 years (Mild dysfluency)** | Provide **parental reassurance**. Most cases in this age group are self-limiting and will show spontaneous resolution. |
| **Symptoms persisting beyond 5 years of age** | Seek **expert opinion**. Initiate speech and language therapy starting in the preschool years to prevent long-term morbidity. |
| **New onset after 5 years of age** | Seek **expert opinion** to rule out acquired causes (neurological illness or emotional trauma) and initiate targeted [[speech therapy]]. |

> [!warning] Diagram Alert
> flowchart for the management of a child presenting with stuttering based on age and persistence

#### Mnemonic for Stuttering
To easily remember the key features and management of stuttering, use the mnemonic **STUTTER**:
*   **S** - **Spasmodic repetition** of syllables and pauses.
*   **T** - **Two to five years** of age is the typical onset.
*   **U** - **Unrelated** to structural orofacial anomalies (e.g., tongue tie).
*   **T** - **Therapy** (speech therapy and language therapy) is required if persistent.
*   **T** - **Trauma** (emotional) or neurological illness can cause the acquired form.
*   **E** - **Expert opinion** is mandatory if it appears or persists after 5 years of age.
*   **R** - **Reassurance** is the primary management for young children, as it often resolves spontaneously.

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
