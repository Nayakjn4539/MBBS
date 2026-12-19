---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 116
---

# Acute Retroviral Syndrome

### Acute Retroviral Syndrome (Primary HIV Infection)

**Acute retroviral syndrome**, also known as acute seroconversion syndrome, is the initial symptomatic stage of [[Human immunodeficiency virus]] (HIV) infection. It typically develops several weeks after the initial exposure to the virus. The clinical presentation closely mimics primary [[Epstein-Barr virus]] (EBV) infection (infectious mononucleosis) but has distinct mucocutaneous and neurological features.

---

#### Pathophysiology
During the acute phase of [[HIV  AIDS|HIV infection]], there is rapid viral replication leading to a high viral load. This is accompanied by an abrupt and significant fall in the Th-cell count (CD4+ T-helper cells). This transient but profound level of immune impairment during seroconversion may occasionally allow for the early appearance of opportunistic infections, such as [[Candidiasis-Oral|oral candidiasis]] or Pneumocystis jirovecii pneumonia. 

> [!warning] Diagram Alert
> flowchart showing the timeline from initial HIV infection to acute retroviral syndrome, detailing the initial spike in viral load and sudden drop in CD4+ T cell count, followed by seroconversion and resolution of acute symptoms

---

#### Clinical Features

The syndrome presents with a variety of systemic, mucocutaneous, and neurological manifestations. 

**1. Systemic and Lymphoreticular Manifestations**
*   **Constitutional Symptoms:** High fever, severe sore throat, and marked malaise.
*   **Lymphoreticular Involvement:** 
    *   Cervical adenopathy or persistent generalized lymphadenopathy.
    *   Hepatosplenomegaly.

**2. Cutaneous Manifestations**
The skin eruption is often polymorphous and is highly characteristic of the syndrome:
*   **Maculopapular Eruption:** The most characteristic finding is a papular eruption consisting of discrete, slightly scaly, oval lesions primarily distributed over the upper trunk.
*   ***Pityriasis Rosea-like Appearance:*** The rash has a superficial resemblance to [[pityriasis rosea]], but peripheral scale is less prominent, and there may be focal hemorrhage within the lesions.
*   ***Gianotti-Crosti-like Eruption:*** A Gianotti-Crosti-like papular eruption can also occur.
*   **Acral Lesions:** Purpuric lesions may appear along the margins of the palms and soles, resembling an immune complex disease.

**3. Mucosal Manifestations**
Mucosal involvement is a hallmark of the syndrome and is often severe enough to limit oral intake:
*   **Ulcerations:** Erosions resemble aphthae but are generally larger and more widespread. 
*   **Sites of Involvement:** The ulcers can affect all parts of the mouth, pharynx, esophagus, and anal mucosa. Genital and rectal ulcerations are also very common.
*   **Symptomatology:** Severe [[dysphagia]] (difficulty swallowing) is prominent due to oropharyngeal and esophageal involvement.

**4. Neuropsychiatric Manifestations**
Neurological involvement can be diverse and occasionally severe:
*   [[Acute Bacterial Meningitis|Meningoencephalitis]]
*   Psychosis
*   **Neuropathies:** Including [[Inherited Peripheral Neuropathy|peripheral neuropathy]], facial palsy, [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]], brachial neuritis, and radiculopathy.

---

#### Diagnostic Approach

A high index of suspicion is required when an at-risk individual presents with a mononucleosis-like illness accompanied by a rash and mucosal ulcers.

| Diagnostic Modality | Utility in Acute Retroviral Syndrome |
| :--- | :--- |
| **p24 antigen test** | Highly useful. Becomes positive before antibodies are formed (window period). |
| **[[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)** | The most sensitive test for detecting active viral replication (detects HIV DNA/RNA) during the acute phase when antibodies are absent. |
| **[[Enzyme-linked immunosorbent assay]] (ELISA)** | May yield a false-negative result if performed too early before seroconversion (during the window period). |
| **Western blot** | Confirmatory test for antibodies, but similarly may be negative or indeterminate during the earliest stages of acute infection. |

---

#### Mnemonic for Acute Retroviral Syndrome
Remember the acronym **SHIVER** to recall the classic presentation:
*   **S** - **S**ore throat / **S**wallowing difficulty (dysphagia)
*   **H** - **H**epatosplenomegaly
*   **I** - **I**mmune drop (abrupt fall in Th-cell count)
*   **V** - **V**iral rash (polymorphous, upper trunk, purpuric on palms/soles)
*   **E** - **E**nlarged lymph nodes / **E**ncephalopathy
*   **R** - **R**ectal, genital, and oral ulcerations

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
