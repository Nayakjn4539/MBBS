---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 202
---

# mumps

### Etiology and Epidemiology
*   **Pathogen**: Mumps is caused by the [[mumps virus]], which is an RNA virus belonging to the Paramyxoviridae family. It has only one recognized serotype.
*   **Target Age Group**: Predominantly affects unimmunized children aged 2 to 5 years, with peaks occurring during the winter season. 
*   **Transmission**: Spread occurs from person to person via airborne droplets, direct contact with infected saliva, or through contaminated fomites. Humans are the only natural hosts.
*   **Infectivity**: It is a highly contagious disease, frequently occurring in epidemics, with a secondary attack rate of 80% among susceptible contacts. 
*   **Incubation Period**: Typically ranges from 2 to 4 weeks.
*   **Period of Communicability**: The patient is infective from 24 to 48 hours before the appearance of glandular swelling until 3 to 5 days after the swelling subsides. 
*   **Immunity**: Natural infection provides lifelong immunity.

### Clinical Features
Nearly half of the infections caused by the mumps virus are subclinical.
*   **Prodromal Stage**: Features are usually minimal but can include mild fever, malaise, and headache.
*   **Glandular Involvement**:
    *   The parotid gland is the most commonly affected structure.
    *   Swelling is typically unilateral at onset but progresses to involve both glands in 70–80% of cases.
    *   The severe enlargement obliterates the angle of the [[mandible]] and displaces the pinna upwards and outwards (a characteristic visual sign from behind).
    *   Accompanied by localized pain and jaw tenderness.
    *   Less commonly, the submandibular glands and sublingual glands may also be involved.
*   **Cutaneous Manifestations**: An infrequent truncal maculopapular rash may sometimes occur.

> [!warning] Diagram Alert
> Illustration of the face and neck showing the normal anatomy versus the swollen parotid gland obliterating the angle of the mandible and displacing the pinna

### Differential Diagnosis
The clinical presentation must be distinguished from other causes of parotid or cervical swelling:
*   **Viral Parotitis**: Infections by [[influenza virus]], [[parainfluenza virus]], [[coxsackie virus]], [[cytomegalovirus]] (CMV), or [[human immunodeficiency virus]] (HIV).
*   **Bacterial Parotitis**: Acute suppurative infections.
*   **Other structural/inflammatory causes**: Salivary calculus (stones blocking the duct) or cervical lymphadenitis.

### Complications
Complications can involve multiple organ systems and occasionally precede the onset of parotitis.

| Organ System | Specific Complication | Description |
| :--- | :--- | :--- |
| **Central Nervous System (CNS)** | Aseptic meningitis / [[Acute Bacterial Meningitis\|Meningoencephalitis]] | The most frequent complication in children, occurring in 1–10% of cases. It is usually benign. Other CNS issues include post-infectious demyelinating encephalitis, and aqueduct stenosis leading to [[hydrocephalus]]. |
| **Genitourinary (Males)** | [[Epididymo-orchitis]] | Seen primarily in adolescents and adults, typically 1–2 weeks after parotitis. Characterized by fever, vomiting, and tender testicular swelling. Testicular atrophy may occur in 30% of affected testicles, but infertility/sterility is rare. |
| **Genitourinary (Females)**| Oophoritis | Occurs in postpubertal females. |
| **Gastrointestinal** | [[Acute Pancreatitis\|Pancreatitis]] | Can cause significant abdominal pain and vomiting. |
| **Cardiovascular** | [[Myocarditis]] | Inflammatory involvement of the heart muscle. |
| **Auditory** | [[Sensorineural deafness]] | Usually unilateral; a major cause of acquired childhood hearing loss. |
| **Musculoskeletal** | [[Arthritis]] | Usually transient joint inflammation. |

> **Mnemonic for Mumps Complications: "MUMPS"**
> **M**eningitis (Aseptic) / Meningoencephalitis
> **U**nilateral nerve deafness (Sensorineural)
> **M**yocarditis / Myalgia
> **P**ancreatitis / Parotitis
> **S**terility (rare, but Orchitis/Oophoritis are classic)

### Diagnosis
*   The diagnosis is primarily clinical based on the characteristic parotid swelling.
*   Confirmation can be achieved through viral isolation or by demonstrating a significant rise in specific antibody titers (IgM/IgG) during the course of the illness.

### Management
*   **Supportive Care**: There is no specific antiviral treatment. Management revolves around symptom relief using [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] and antipyretics for pain and fever.
*   **Hydration**: Maintaining adequate fluid intake is essential.
*   **Prognosis**: The condition is generally self-limiting and carries a good prognosis.

### Prevention
*   **Immunization**: Highly preventable via the live-attenuated MMR vaccine (Measles, Mumps, Rubella).
*   **Schedule**: Typically administered at 12–15 months of age, with a booster dose at 4–6 years of age.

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
