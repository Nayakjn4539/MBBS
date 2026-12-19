---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 144
---

# Orientia tsutsugamushi

### Orientia tsutsugamushi and [[Scrub Typhus]]

**Overview**
*   **Agent:** Orientia tsutsugamushi is an obligate intracellular, Gram-negative bacterium belonging to the family Rickettsiaceae.
*   **Disease:** It is the causative agent of Scrub typhus.

**Epidemiology and Transmission**
*   **Vector:** The infection is transmitted to humans by the bite of an infected Trombiculid mite (also known as a chigger). 
*   **Geographical Distribution:** The disease is highly prevalent in Southeast Asia, Japan, China, the Philippines, India, Pakistan, Afghanistan, tropical Australia, New Guinea, and the Pacific Islands. In India, it was historically noted during the Second World War in Assam and West Bengal and remains widespread today.
*   **The Zoonotic tetrad:** Four specific elements are absolutely essential to maintain *O. tsutsugamushi* in nature:
    1.  Trombiculid mites
    2.  Small mammals (e.g., field mice, rats, and shrews)
    3.  Secondary scrub vegetations or forests (which gives the disease the name "scrub typhus")
    4.  Wet season (the period when mites lay their eggs)

> [!warning] Diagram Alert
> Life cycle of Orientia tsutsugamushi illustrating the Zoonotic Tetrad, showing the interaction between trombiculid mites, rodent reservoirs, scrub vegetation, and human infection

**Clinical Manifestations**
*   **Classic Symptoms:** Patients present with an acute febrile illness characterized by [[Fever]], Headache, Myalgia, and a Maculopapular rash.
*   **Rash Incidence:** The rash is observed in approximately 50% of infected individuals.
*   **Pathognomonic Sign:** A characteristic Black eschar (a necrotic, punched-out ulcer with a blackened scab) develops at the site of the mite bite. The eschar is present in about 35% of cases.

*Mnemonic for Scrub Typhus Features:* **SCRUB**
*   **S**econdary scrub vegetation (habitat).
*   **C**higger bites (Trombiculid mites).
*   **R**ash and Red-hot fever.
*   **U**lcer with a dark crust.
*   **B**lack eschar.

**Laboratory Diagnosis**
*   **Microscopy:** The organism is not visualizable on standard light microscopy using ordinary stains.
*   **Culture:** As an obligate intracellular pathogen, it is generally non-cultivable on standard cell-free artificial culture media. 
*   **Serology:** 
    *   **Weil-Felix test:** This is a non-specific agglutination test that detects cross-reacting rickettsial antibodies against *Proteus* antigens.
    *   For *Orientia tsutsugamushi*, the test is strongly positive for the **Proteus OXK antigen (OXK +++)**, while tests for OX19 and OX2 antigens are negative.

**Comparison of Rickettsial Diseases and Weil-Felix Reactions**

| Disease | Causative Agent | Vector | Weil-Felix Reaction |
| :--- | :--- | :--- | :--- |
| Scrub typhus | *Orientia tsutsugamushi* | Trombiculid mite | **OXK +++** (All others negative) |
| [[Epidemic typhus]] | *Rickettsia prowazekii* | Louse | OX19 ++++ (OX2 +/-) |
| [[Endemic typhus]] | *Rickettsia typhi* | Flea | OX19 ++++ (OX2 +/-) |
| [[Rocky Mountain spotted fever]] | *Rickettsia rickettsii* | Hard tick | OX19 ++ (OX2 ++) |

**Treatment**
*   **Drug of Choice:** [[Doxycycline]] is the first-line antibiotic treatment for scrub typhus.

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
