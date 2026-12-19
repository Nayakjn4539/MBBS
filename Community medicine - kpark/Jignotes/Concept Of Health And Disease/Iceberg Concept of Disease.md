---
status: pending
tags: []
subject: Community medicine - kpark
topic: Concept Of Health And Disease
up: 12
---

# Iceberg Concept of Disease

The **Iceberg Phenomenon** provides a vivid analogy to explain the distribution of disease in a community. Just as the major portion of an iceberg remains hidden underwater, a significant proportion of disease burden in a community remains undetected.

> [!warning] Diagram Alert
> Draw an iceberg floating in water. Label the tip above water as "Clinical Cases", the water surface as "Waterline", and the large submerged portion as "Subclinical/Undiagnosed Cases/Carriers".

#### Components of the Iceberg

1.  **The Floating Tip**
    *   Represents the **clinical cases** (symptomatic cases).
    *   These constitute the individuals who have sought medical care and are diagnosed.
    *   This is the portion seen by the physician or clinician in hospitals.
    *   **Limitation:** Basing health policies only on this portion leads to the **Clinician’s Fallacy** (an inaccurate view of the nature/cause of disease due to studying only severe cases).

2.  **The Waterline**
    *   Represents the **demarcation** between apparent (clinical) and inapparent (sub-clinical) disease.

3.  **The Submerged Portion**
    *   Represents the **hidden mass of disease**.
    *   It constitutes the vast majority of cases in the community.
    *   **Includes:**
        *   Latent infections.
        *   Inapparent/Sub-clinical cases.
        *   Pre-symptomatic cases.
        *   Undiagnosed cases.
        *   [[Carriers]] (in infectious diseases).
    *   This portion is the primary concern of the **Epidemiologist**.

#### Clinician vs. Epidemiologist Perspective

| Feature | Clinician | Epidemiologist |
| :--- | :--- | :--- |
| **Focus** | Diagnosis and treatment of the individual. | Diagnosis and management of the community. |
| **View of Disease** | Sees only the **Tip of the Iceberg**. | Concerned with the **Submerged Portion** (Hidden mass). |
| **Primary Tool** | Diagnostic Tests. | Screening Tests. |
| **Objective** | Cure the patient. | Prevention and control in the population. |

#### Examples

This concept applies to both communicable and non-communicable diseases where a large percentage of cases remain undiagnosed ("hidden").

*   **Non-Communicable Diseases:**
    *   [[Cardiovascular Diseases|Hypertension]] (See *Rule of Halves*).
    *   [[Diabetes Mellitus]].
    *   Anemia.
    *   Malnutrition.
    *   Mental Illness.
*   **Communicable Diseases:**
    *   Polio (Ratio of clinical to subclinical cases is 1:1000).
    *   Hepatitis A.
    *   Japanese Encephalitis.

#### Exceptions to the Iceberg Phenomenon

Not all diseases show the iceberg phenomenon. In some diseases, distinct clinical features appear in almost everyone who is infected; therefore, there is no "hidden" portion.

**Mnemonic for Exceptions: Mr. TRR**
*   **M** – [[Measles]]
*   **R** – [[Rabies]] (almost 100% fatality; no hidden carriers).
*   **T** – [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]]
*   **R** – [[Rubella]] (Clinical Rubella, though mild, often manifests rash).

#### Clinical Relevance

1.  **Screening:** The main utility of the iceberg concept is to justify the need for **screening programs**. We must actively search for the submerged portion (undiagnosed cases) to prevent complications and transmission.
2.  **Surveillance:** Routine notification systems often only pick up the "tip" (passive surveillance). To define the true disease load, [[Iceberg Concept of Disease|Sentinel Surveillance]] or active case finding is required.
3.  **Control:** In infectious diseases like Polio or COVID-19, controlling the "tip" (clinical cases) is insufficient because the "submerged" asymptomatic carriers continue to spread the infection.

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
