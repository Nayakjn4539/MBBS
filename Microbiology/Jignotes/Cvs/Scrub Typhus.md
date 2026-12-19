---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 487
---

# Scrub Typhus

#### Etiology and Epidemiology
*   **Causative Agent:** [[Orientia tsutsugamushi]] (an obligate intracellular bacterium, formerly classified as *Rickettsia tsutsugamushi*).
*   **Vector:** Trombiculid mite (specifically the larval stage, commonly known as a chigger). 
*   **Reservoir:** Small mammals, predominantly wild rodents like field mice and shrews. The mites themselves act as a natural reservoir via transovarian transmission (passing the bacteria from adult mites to their eggs).
*   **Host:** Humans act as accidental dead-end hosts.
*   **Geographical Distribution:** Highly endemic in the "Tsutsugamushi triangle," which encompasses Japan, China, Southeast Asia, India, and Northern Australia.

#### The Zoonotic Tetrad of Scrub Typhus
Four interconnected ecological elements are essential to maintain Orientia tsutsugamushi in nature:
1.  Trombiculid mites (vector and reservoir)
2.  Small mammals (e.g., field mice, rats, shrews)
3.  Secondary scrub vegetations or forests (providing the habitat, hence the name "scrub typhus")
4.  Wet season (the optimal time when mites lay eggs)

> [!warning] Diagram Alert
> life cycle and transmission of orientia tsutsugamushi involving trombiculid mites, rodents, and human accidental hosts

#### Pathogenesis
*   The infection is transmitted to a human through the bite of an infected chigger.
*   The bacteria multiply locally at the site of inoculation, triggering localized tissue necrosis and the formation of a characteristic black eschar.
*   The organisms then disseminate via the bloodstream and lymphatics, invading the endothelial cells of capillaries.
*   Intracellular multiplication leads to widespread [[vasculitis]], micro-hemorrhages, and subsequent ischemia in various organ systems, including the cardiovascular system (leading to [[myocarditis]]), the central nervous system, and the lungs.

#### Clinical Manifestations
*   **Incubation Period:** Usually 1 to 2 weeks (average 10 days).
*   **Primary Lesion:** A painless papule develops at the bite site, which eventually ulcerates and forms a necrotic black eschar with a surrounding margin of erythema.
*   **Systemic Symptoms:**
    *   Sudden onset of high-grade fever, chills, and severe headache.
    *   Generalized myalgia and arthralgia.
    *   Generalized lymphadenopathy and [[Chronic Liver Disease|hepatosplenomegaly]].
*   **Cutaneous Signs:** A maculopapular rash typically appears around the 5th day of illness, starting on the trunk and spreading centrifugally to the extremities.
*   **Complications:** If left untreated, the generalized vasculitis can progress to interstitial [[pneumonia]], [[Acute Bacterial Meningitis|meningoencephalitis]], acute [[Acute renal failure|renal failure]], and life-threatening myocarditis (cardiovascular collapse).

> [!warning] Diagram Alert
> characteristic black eschar on the skin caused by a mite bite in scrub typhus

#### Laboratory Diagnosis
Diagnostic tests for Scrub Typhus are broadly divided into non-specific serology, specific serology, and molecular methods. Routine Gram stain is poorly effective as the organisms are extremely small and obligate intracellular pathogens.

| Diagnostic Method | Test Details | Clinical Significance |
| :--- | :--- | :--- |
| **Non-specific Serology** | Weil-Felix test | Agglutination of patient serum with Proteus mirabilis **OX-K** antigen. Strongly positive (+++). |
| **Specific Serology** | Indirect immunofluorescence assay (IFA) | Considered the gold standard for detecting specific antibodies against Orientia tsutsugamushi. |
| **Specific Serology** | [[Enzyme-linked immunosorbent assay]] (ELISA) | High sensitivity for detecting specific IgM and IgG antibodies. IgM indicates acute infection. |
| **Molecular Methods** | [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR) | Targets specific genes (e.g., 56-kDa outer membrane protein antigen gene). Highly specific and useful in the early phase of the disease before antibodies rise. |

> **Mnemonic for Weil-Felix Test matching:**
> **"O.K. Scrub"**
> **O**rientia tsutsugamushi causes **Scrub** typhus and is positive for **OX-K** antigen. Another fun association: **Mites Scrub** (Mite vector = Scrub typhus).

##### Weil-Felix Test Reactions in Rickettsial Diseases
To differentiate Scrub Typhus from other rickettsial diseases using the Weil-Felix test:

| Rickettsial Disease | Proteus OX-19 | Proteus OX-2 | Proteus OX-K |
| :--- | :--- | :--- | :--- |
| Epidemic & Endemic Typhus | ++++ | +/- | Negative |
| Spotted Fever Group | ++ | ++ | Negative |
| **Scrub Typhus** | **Negative** | **Negative** | **+++** |
| Q fever & Rickettsialpox | Negative | Negative | Negative |

#### Treatment
*   **Drug of Choice:** [[Doxycycline]] is the first-line treatment and is highly effective. 
*   **Alternative Agents:** [[Chloramphenicol]], [[Azithromycin]] (especially useful as a safe alternative in pregnant women and young children), and [[Rifampicin]] can be used in areas reporting doxycycline resistance.

#### Prevention and Control
*   **Personal Protection:** Use of protective clothing and topical mite repellents when entering endemic scrub habitats.
*   **Vector Control:** Clearing of secondary scrub vegetation and systematic rodent control.
*   *Note:* Currently, no effective vaccine is available for Scrub Typhus due to the extreme antigenic variation among strains of Orientia tsutsugamushi.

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
