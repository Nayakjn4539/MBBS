---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 118
---

# Immune Reconstitution Inflammatory Syndrome

### Definition and Pathogenesis

Immune Reconstitution Inflammatory Syndrome (IRIS), also referred to as immune restoration inflammatory syndrome, is an exaggerated inflammatory response that occurs in immunosuppressed patients, typically those with [[HIV  AIDS|HIV]], following the initiation of [[Ritonavir|Highly Active Antiretroviral Therapy]] (HAART). 

The primary mechanism involves the rapid restoration of immune system competence. Specifically, HAART enhances both the number and the function of Th cells (T-helper cells). This sudden immunocompetence triggers an aggressive inflammatory reaction against previously subclinical, latent, or treated opportunistic pathogens and antigens.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of HIV infection, initiation of HAART, the rapid rise in Th cell count, and the subsequent trigger of IRIS resulting in cutaneous flares.

### Clinical Features and Cutaneous Manifestations

IRIS can present with a wide variety of dermatological and systemic conditions. It may either "unmask" a previously unrecognized infection or cause a paradoxical "flare" or worsening of a known, pre-existing condition. 

#### 1. Viral Infections
*   **[[Oral Hairy Leukoplakia]] (OHL):** Characterized by poorly demarcated, corrugated white plaques on the lateral aspects of the tongue. OHL is commonly associated with [[Epstein-Barr virus]] (EBV) and can present as a direct manifestation of IRIS.
*   **[[Molluscum Contagiosum]]:** Normally presenting as pearly white, umbilicated papules, this condition can become severely inflamed during IRIS. Patients may also develop recurrent giant molluscum contagiosum.
*   **[[Human Papilloma Virus|Human Papillomavirus]] (HPV):** Immune reconstitution can trigger condyloma overgrowth and occasionally manifest as a massive, locally destructive Buschke-Loewenstein lesion (giant condyloma acuminatum).

#### 2. Inflammatory Dermatoses
*   **Eosinophilic Folliculitis (EF):** An intensely pruritic, papulopustular eruption. The initiation of HAART often leads to an acute flare of EF as part of IRIS; however, this initial worsening typically precedes the eventual resolution of the disease.
*   **[[Sarcoidosis]]:** The restoration of Th cells can precipitate systemic and cutaneous sarcoidosis. In some patients, this specifically presents as tattoo granulomas (granulomatous inflammation localized to pre-existing tattoos).

#### 3. Neoplastic Conditions
*   **[[Kaposi Sarcoma]] (KS):** While HAART is the primary treatment for early KS, the sudden immune recovery can paradoxically trigger a severe, sometimes fatal flare of Kaposi sarcoma lesions.

#### 4. Bacterial, Mycobacterial, and Parasitic Infections
*   **[[Leprosy]] (Hansen's Disease):** The sudden return of cell-mediated immunity can lead to the "unmasking" of underlying [[Mycobacterium leprae]] infections.
*   **[[Tuberculosis]]:** Similarly, patients may develop severe inflammatory reactions to [[Mycobacterium tuberculosis]].
*   **Post-Kala-Azar Dermal Leishmaniasis (PKDL):** Can occur as a paradoxical immune reconstitution syndrome related to previous [[visceral leishmaniasis]].

### Summary of Conditions Associated with IRIS

| Category | Disease/Condition | Classic Presentation in IRIS |
| :--- | :--- | :--- |
| **Viral** | Oral Hairy Leukoplakia | Corrugated white plaques on the lateral tongue |
| **Viral** | Molluscum Contagiosum | Inflamed or recurrent giant umbilicated papules |
| **Viral** | Human Papillomavirus | Condyloma overgrowth; Buschke-Loewenstein lesion |
| **Inflammatory** | Eosinophilic Folliculitis | Initial severe flare of pruritic follicular papules, followed by resolution |
| **Inflammatory** | Sarcoidosis | Systemic signs, cutaneous granulomas, or tattoo granulomas |
| **Neoplastic** | Kaposi Sarcoma | Paradoxical, potentially fatal flare of vascular tumors |
| **Mycobacterial** | Leprosy | Unmasking of latent infection with sudden neural or cutaneous signs |
| **Mycobacterial** | Tuberculosis | Severe, focal inflammatory reaction to previously silent TB |
| **Parasitic** | Post-Kala-Azar Dermal Leishmaniasis | Paradoxical eruption of hypopigmented macules or juicy nodules |

### Prognosis and Management
*   *Observation vs. Intervention:* Many manifestations, such as the flare of Eosinophilic Folliculitis, are self-limiting and will eventually resolve as the immune system stabilizes. 
*   *Supportive Care:* Treatment relies on managing the specific unmasked infection or controlling the severe inflammatory response while maintaining the patient on Highly Active Antiretroviral Therapy.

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
