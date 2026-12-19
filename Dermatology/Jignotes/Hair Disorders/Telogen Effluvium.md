---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 205
---

# Telogen Effluvium

Telogen effluvium is a common form of non-cicatricial alopecia characterized by a diffuse and prominent shedding of telogen hairs. Normally, individuals lose about 100 to 150 hairs daily, but in telogen effluvium, this loss can exceed 150 to 400 hairs per day. 

#### Pathophysiology and the Hair Cycle
To understand this condition, one must understand the normal hair cycle, which consists of the anagen phase (growing, ~85% of hair), catagen phase (transition), and telogen phase (resting, ~13% of hair).
*   Under the influence of severe systemic stressors, there is a premature follicular transition of hair from the anagen phase into the telogen phase.
*   These affected hairs remain in the telogen phase for approximately 3 months before they eventually fall out, a shedding process known as teloptosis.
*   The lag period between the loss of a telogen hair and the emergence of a new anagen hair is termed kenogen.

> [!warning] Diagram Alert
> diagram illustrating the normal hair cycle phases anagen catagen telogen and the premature transition seen in telogen effluvium

#### Etiology and Triggers
The shedding typically occurs 2 to 3 months after a precipitating event. However, approximately 25% of patients may not report a clear history of an antecedent illness. Common documented triggers include:
*   The postpartum period (post-pregnancy).
*   Severe infections such as [[malaria]], [[Enteric Fever|typhoid]], or [[COVID-19]].
*   Major [[Tympanic Membrane#Surgical Procedures|surgical procedures]].

> **Mnemonic for Triggers:** **STRIPES**
> *   **S**urgery
> *   **T**yphoid/Trauma
> *   **R**espiratory or systemic infections (e.g., COVID-19)
> *   **I**llness (severe)
> *   **P**regnancy (postpartum)
> *   **E**motional stress
> *   **S**ystemic stressors

#### Clinical Features
*   **Acute Telogen Effluvium:** Presents with an abrupt onset of generalized, diffuse thinning of hair. Hair shedding is highly prominent, but there are strictly no bare patches and no widening of the hair parting. 
*   **Chronic Telogen Effluvium (CTE):** This variant is defined when the shedding develops insidiously and persists for more than 6 months. Patients frequently report losing >100 hairs daily over prolonged periods, leading to a visibly reduced volume of hair. 
*   **Key Negative Finding:** There is a notable absence of follicular miniaturization, which is a critical feature to differentiate it from [[androgenetic alopecia]].

#### Diagnosis and Investigations
*   **Daily Hair Counts:** Patients can be instructed to collect and count shed hairs daily, taking care to gather them from washing, the bed, and combs/brushes. 
*   **Combing Session:** Alternatively, hairs lost during a standardized 1-minute combing session can be quantified.
*   **Hair Pull Test:** Usually positive in active disease, yielding predominantly telogen hairs.
*   **Trichogram:** A microscopic examination of plucked hairs reveals a telogen count of greater than 25%.
*   **Scalp Biopsy:** If a biopsy is performed to confirm the diagnosis, the histopathological features of telogen effluvium are much better demonstrated utilizing transverse (horizontal) sections of the specimen rather than vertical sections.

#### Differential Diagnosis
It is essential to differentiate telogen effluvium from other common non-scarring hair loss disorders.

| Feature | Telogen Effluvium | Androgenetic Alopecia | [[Alopecia Areata]] |
| :--- | :--- | :--- | :--- |
| **Hair Loss Distribution** | Generalized | Focal balding pattern | Usually patchy but can be generalized |
| **Onset and Course** | Abrupt onset; triggered by stressors | Gradual onset with steady progression | Abrupt onset; often waxes and wanes with relapses |
| **Clinical Appearance** | Diffuse thinning with strictly no bare patches | Thinning with or without bare patches | Thinning with abrupt bare patches |
| **Degree of Shedding** | Prominent | Minimal | Prominent |
| **Hair Pull Test** | Positive (yielding telogen hairs) | Usually negative | Positive (yielding dystrophic anagen and telogen hairs) |

#### Management and Treatment
*   **Reassurance and Observation:** Time is often the greatest healer for acute cases; hair fall typically stops spontaneously within 2 to 3 months once the trigger is removed, although complete regrowth may take longer and sometimes be incomplete.
*   **Medical Therapy:** Topical minoxidil 2% may be tried to stimulate growth, particularly in cases of chronic telogen effluvium.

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
