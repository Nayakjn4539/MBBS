---
status: pending
tags: []
subject: Dermatology
topic: Rickettsial Diseases
up: 105
---
# Rocky Mountain Spotted Fever

#### Etiology and Vectors
Rocky Mountain spotted fever (RMSF) is a systemic illness belonging to the spotted fever group of rickettsial diseases. 
*   **Pathogen:** It is caused by Rickettsia rickettsii, which are obligate, intracellular, gram-negative bacteria.
*   **Transmission:** The infection is transmitted to humans via insect inoculation from an infected tick bite. 
*   **Vectors:** The primary tick vectors include:
    *   Wood tick (*Dermacentor andersoni*) – predominantly in western US states.
    *   Dog tick (*Dermacentor variabilis*) – predominantly in eastern US states.
    *   Brown dog tick (*Rhipicephalus sanguineus*).
    *   Lone star tick (*Amblyomma americanum*).

#### Clinical Features
The incubation period for Rocky Mountain spotted fever is typically 1 to 2 weeks following the initial tick bite. 

**Systemic Symptoms:**
*   Onset of severe chills and [[fever]].
*   Weakness, headache, malaise, and prostration.

**Cutaneous Manifestations (The Rash):**
*   **Initial Appearance:** The eruption characteristically begins on the ankles, wrists, and forehead (distinguishing it from [[typhus]], which typically begins on the trunk).
*   **Progression:** The rash spreads centrally to the trunk over 6 to 18 hours. 
*   **Morphology:** Initial lesions present as small, red macules that blanch on pressure. In untreated patients, these rapidly evolve into papules.
*   **Late Stage:** Over 2 to 4 days, the lesions progress to become petechial lesions and hemorrhagic lesions.

> [!warning] Diagram Alert
> Distribution and centripetal spread (wrists/ankles spreading inward to the trunk) of the petechial rash in Rocky Mountain Spotted Fever

*Mnemonic for RMSF Rash Spread:* 
**R**ocky **M**ountain **S**potted **F**ever rash moves from the **R**adius (wrists) and **M**alleolus (ankles) **S**traight to the **F**ront (trunk).

#### Pathogenesis and Histopathology
*   The primary underlying pathologic process driving the cutaneous manifestations is a [[vasculitis]] of the skin. 

#### Diagnosis
*   **Clinical Suspicion:** Diagnosis is usually made on a clinical basis due to the acute necessity of treatment. 
*   **Confirmatory Testing:** Indirect fluorescence antibody testing (IFA) is the standard for confirmation.
*   **Verification:** Testing may be verified by Western blot or [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR).
*   **Tissue Analysis:** Rickettsia rickettsii can sometimes be found in the initial macules by applying a fluorescent antibody technique to frozen sections; while this method is highly specific, it is not very sensitive.

#### Treatment and Management
Prompt initiation of therapy is essential to prevent life-threatening complications.

| Therapy Line | Drug of Choice | Dosage and Duration |
| :--- | :--- | :--- |
| **First-Line** | [[Doxycycline]] | 100 mg twice daily for 7 days |

*   **Prognosis:** With appropriate and timely antibiotic therapy, the prognosis is generally good, and systemic complications are minimal.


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
