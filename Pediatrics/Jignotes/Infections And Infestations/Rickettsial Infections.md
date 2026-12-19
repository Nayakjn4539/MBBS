---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 228
---

# Rickettsial Infections

### Rickettsial Diseases: An Overview

**[[Rickettsial diseases]]** are a group of illnesses caused by intracellular bacteria. They are increasingly being recognized and reported globally. In India, the two most common presentations are **Indian tick typhus** and **[[Scrub typhus]]**. 

Despite their prevalence, they are often under-reported due to a low index of suspicion, non-specific early clinical features, and the lack of readily available, sensitive, and specific diagnostic tests. Paradoxically, in highly endemic areas, they may be overdiagnosed, leading to the irrational use of empirical antibiotics like **[[doxycycline]]** for unexplained fevers.

---

### Etiology and Transmission

*   **Organisms:** The causative agents are **Rickettsia species**, which are obligate **intracellular proteobacteria**. **[[Orientia tsutsugamushi]]** is specifically responsible for **Scrub typhus**.
*   **Incubation Period:** Usually ranges from **1 to 2 weeks**.
*   **Vectors:** The infections are spread by arthropod vectors, which include **[[ticks]]**, **[[mites]]** (chiggers), **[[fleas]]**, and **[[lice]]**.
*   **Epidemiological Clues:**
    *   History of a **tick bite** or exposure to vector habitats within 14 days of illness.
    *   Visits to areas with uncut grass, rice fields, river banks, or animal sheds.
    *   Travel to known endemic areas or exposure to rodents.
    *   Clustering of multiple cases within a family.
    *   Can affect individuals of all ages, including neonates.

*Mnemonic to remember the vectors:* **TFLM** (Ticks, Fleas, Lice, Mites)

---

### Clinical Features

The clinical presentation of **rickettsial infections** can be highly variable, ranging from mild, non-specific febrile illness to severe systemic involvement. 

#### General Presentations
*   **Fever without localization** lasting for more than 5 days.
*   **Sepsis of unclear etiology**.
*   Fever accompanied by a rash or edema.
*   Fever with severe headache, myalgia, or arthralgia.
*   Presence of **[[Chronic Liver Disease|hepatosplenomegaly]]** or **lymphadenopathy**.
*   Systemic complications: **[[Acute kidney injury]]** (AKI), hepatic involvement, or **Acute encephalitis syndrome** (AES). 
    *   *Note on AES:* About 15–20% of **scrub typhus** cases are associated with **[[Acute Bacterial Meningitis|meningoencephalitis]]**, clinically resembling tuberculous meningitis but with a relatively long history.

#### Specific Hallmarks
*   **Fever:** High-grade, typically associated with significant myalgia and arthralgia.
*   **Rash:** A classic **maculopapular rash** that is highly pruritic. It characteristically exhibits a **centripetal spread** and frequently involves the palms and soles (a highly characteristic finding).
*   **Eschar:** This is considered pathognomonic for **rickettsial disease**.
    *   It is usually a single, crusty, **necrotic lesion** located at the site of the vector bite.
    *   Its appearance often resembles the skin burn from a cigarette butt.

> [!warning] Diagram Alert
> Photographs showing the characteristic maculopapular rash on palms and soles, and a typical eschar lesion resembling a cigarette burn

---

### Differential Diagnosis

The presentation can mimic several other common and severe pediatric illnesses:

| Category | Differential Diagnosis |
| :--- | :--- |
| **Viral Infections** | **Enterovirus infections**, **[[Measles]]** |
| **Bacterial Infections** | **[[Typhoid fever]]**, **[[Leptospirosis]]** |
| **Protozoal Infections** | **[[Malaria]]** |
| **Systemic Illnesses** | **[[Kawasaki disease]]** |

---

### Investigations and Diagnosis

Diagnosis involves a combination of routine laboratory pointers and specific serological or molecular tests. 

#### Routine Laboratory Pointers
*   **Complete Blood Count:** Often shows a decreased white blood cell (WBC) count (**[[leukopenia]]**) and **[[Drug Induced Thrombocytopenia|thrombocytopenia]]**.
*   **Liver Function Tests:** Elevated transaminases (increased SGPT/ALT).
*   **Inflammatory Markers:** Increased **ESR** (ESR) and **[[C-Reactive Protein#C-Reactive Protein|C-reactive protein]]** (CRP).

#### Specific Diagnostic Tests
*   **Weil-Felix test:** A cheap but highly non-specific screening test.
*   **ELISA IgM:** Preferred for routine diagnosis; turns positive after the first week of illness.
*   **[[Immunofluorescence assay]]** (IFA): Considered the gold standard, but it is costly and not widely available.
*   **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR): 100% specific, capable of detecting the organism's DNA, but expensive.

---

### Treatment

*Early empirical treatment should be initiated in suspected cases without waiting for laboratory confirmation, as delayed treatment can lead to high morbidity and mortality.*

*   **Drug of Choice:** **Doxycycline** is the drug of choice and is considered safe across all age groups for this specific indication. 
    *   **Dose:** 2.2 mg/kg twice daily (bd) for children weighing <40 kg; 100 mg twice daily (bd) for those >40 kg.
    *   **Route:** Oral or Intravenous (IV).
    *   **Duration:** Continued for 3 days after the fever subsides, or for a total course of 7–10 days.
    *   **Response:** Typically dramatic, with defervescence and clinical improvement occurring within 48 hours of initiation.
*   **Alternative Agents:** **[[Azithromycin]]**.
*   **Reserve Drug:** **[[Rifampicin]]**.

---

### Prevention

*   **Vector Control:** Implementation of measures to control ticks, mites, and other vectors in the environment.
*   **Personal Protection:** Prompt removal of ticks within 4–5 hours of attachment.
*   **Chemoprophylaxis:** In highly specific, high-risk scenarios, pre-exposure chemoprophylaxis with weekly dosing before and for 6 weeks after a high-risk exposure may be considered.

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
