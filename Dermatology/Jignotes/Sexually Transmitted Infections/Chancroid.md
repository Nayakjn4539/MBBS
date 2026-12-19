---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 109
---

# Chancroid

Chancroid, also known as soft chancre or soft sore, is an infectious, acute, ulcerative sexually transmitted disease. 

#### Etiology and Epidemiology
*   **Causative Agent:** [[Haemophilus ducreyi]] (the Ducrey bacillus), which is a fastidious Gram-negative coccobacillus.
*   **Incubation Period:** Extremely short, ranging from 3 to 7 days.
*   **Demographics:** Primarily occurs in sexually active young adults, with men outnumbering women significantly.
*   **HIV Interaction:** Chancroidal genital ulcer disease strongly facilitates the transmission of [[HIV  AIDS|HIV infection]]. In HIV-infected patients, the incubation period is prolonged, ulcers are more numerous, extragenital sites are more frequently affected, and healing is much slower with a higher antibiotic failure rate.

> **Mnemonic:** You **"do cry"** with ***H. ducreyi*** because the ulcer is extremely painful (unlike the painless ulcer of primary syphilis).

#### Clinical Features
*   **Primary Lesion:** Begins as a small inflammatory pustule which rapidly breaks down.
*   **Ulcer Characteristics:** 
    *   **Number:** Typically presents as multiple ulcers.
    *   **Pain:** Acutely inflamed and extremely tender/painful.
    *   **Base & Edge:** Non-indurated (soft) base with ragged, friable, and undermined edges surrounded by an erythematous halo.
    *   **Floor:** Covered with a dirty-looking necrotic exudate that bleeds easily upon manipulation or touch. 
*   **Sites of Predilection:** 
    *   *Males:* Prepuce, frenulum, and coronal sulcus.
    *   *Females:* Fourchette, vestibule, and labia minora.
*   **Lymphadenopathy:** Unilateral, tender, inflammatory inguinal lymph node swelling known as a bubo develops in about 50% of patients. This bubo may suppurate and spontaneously rupture to form chancroid-like ulcers.

> [!warning] Diagram Alert
> Clinical photograph showing multiple ragged, dirty-looking penile ulcers with an associated unilateral swollen inguinal bubo

#### Complications
*   **Secondary Infection:** Superinfection with Vincent's fusospirochetes can lead to a phagedenic ulcer resulting in severe destruction of the genitalia.
*   **Amputation:** Penile amputation from a deep, transverse ulcer has been reported.

#### Investigations and Diagnosis
Because the clinical presentation can mimic or coexist with other infections (creating "mixed sores"), specific investigations are required to confirm the diagnosis and rule out concurrent STDs.

*   **Smear Examination:** A Gram stain from the ulcer exudate reveals Gram-negative coccobacilli arranged in long parallel strands, classically described as a school of fish appearance or railroad track appearance. This test is rapid but not highly sensitive (diagnostic in ~50% of cases in best hands).
*   **Culture:** Fastidious to culture. Requires special media such as Mueller Hinton agar or chocolatised horse blood agar.
*   **Nucleic Acid Amplification:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) or Multiplex PCR is the most specific and sensitive method, allowing simultaneous detection of *H. ducreyi*, *T. pallidum*, and HSV, though it is expensive and typically used in research.
*   **Mandatory Co-infection Workup:** Darkfield examinations, serologic testing for [[Syphilis]] (VDRL/RPR) initially and monthly for 3 months, and serological testing for HIV and [[Hepatitis B]] must be performed in all patients.

> [!warning] Diagram Alert
> Microscopic illustration depicting Gram-negative coccobacilli clustered together exhibiting the classic 'school of fish' arrangement

#### Differential Diagnosis of Genital Ulcers
A meticulous clinical differentiation is required to distinguish Chancroid from other genital ulcer diseases.

| Feature | Chancroid | [[Syphilis\|Primary Syphilis]] (Chancre) | [[Herpes Genitalis]] | [[Donovanosis]] |
| :--- | :--- | :--- | :--- | :--- |
| **Organism** | *Haemophilus ducreyi* | *Treponema pallidum* | *Herpes simplex virus* | *Klebsiella granulomatis* |
| **Pain** | Extremely painful | Painless | Painful | Asymptomatic |
| **Number** | Multiple | Usually single | Multiple, grouped | Single or few |
| **Base/Induration** | Soft (non-indurated) | Cartilage-hard, indurated | Soft | Firm |
| **Floor & Edges** | Ragged, undermined edge; dirty exudate, bleeds on touch | Smooth edge; clean floor, oozes serum on pressure | Polycyclic erosions from ruptured vesicles | Elevated/serpiginous edge; beefy red floor, bleeds easily |
| **Lymphadenopathy**| Unilateral, tender, suppurative (bubo) | Bilateral, small, shotty, hard, non-tender | Bilateral, enlarged, tender | No lymphadenopathy (may have subcutaneous pseudobuboes) |

#### Treatment and Management

**1. Specific Medical Therapy:**
Patients and their sexual contacts should be treated simultaneously. Standard regimens include:
*   [[Azithromycin]]: 1 g orally, as a single dose.
*   [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]: 250 mg intramuscularly, as a single dose.
*   [[Ciprofloxacin]]: 500 mg orally twice daily for 3 days (or as a 500 mg single dose). Contraindicated in pregnancy.
*   Erythromycin base: 1.5 g daily in divided doses for 7 days (or 500 mg QID for 10-15 days).

**2. Surgical / Procedural Management:**
*   Fluctuant buboes should be managed with aspiration or non-dependent incision and drainage through healthy adjacent skin to prevent spontaneous rupture and chronic ulceration. 
*   Prescribe anti-inflammatory drugs (e.g., ibuprofen) to relieve pain.

**3. Syndromic Management:**
In resource-poor settings without laboratory services, NACO/WHO algorithms use a syndromic approach. 
*   A patient presenting with a non-herpetic genital ulcer is treated concurrently for both Syphilis and Chancroid.
*   **Kit 3 (White Kit):** Contains Inj. Benzathine Penicillin 2.4 MU IM stat and Tab. Azithromycin 1 g stat.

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
