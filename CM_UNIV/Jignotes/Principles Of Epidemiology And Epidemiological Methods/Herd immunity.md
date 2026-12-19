---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 79
---

### Herd Immunity 

Herd immunity (also known as community immunity) is the level of resistance of a community or group of people to a particular disease. It refers to the group protection that extends beyond what is afforded by the protection of directly immunized individuals alone. 

When a large portion of a population (or "herd") is vaccinated or acquires natural immunity, it provides protection to the unprotected and susceptible individuals. This epidemiological theory proposes that in diseases passed from individual to individual, it is difficult to maintain a chain of infection when large numbers of a population are immune. 

The higher the number of immune individuals, the lower the likelihood that a susceptible person will come into contact with an infectious agent. Ultimately, herd immunity provides an <u>immunological barrier</u> to the invasion and spread of disease in the human herd.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of herd immunity where a large group of immunized individuals form an immunological barrier, blocking the transmission of an infectious agent from a disease source to unimmunized, susceptible individuals

#### Elements Contributing to Herd Immunity
*Mnemonic to remember the core elements: **<u>S</u>ick <u>I</u>guanas <u>C</u>ough***
*   **S** - **<u>S</u>**tructure of the herd.
*   **I** - **<u>I</u>**mmunization of the herd.
*   **C** - **<u>C</u>**linical and subclinical infections occurring in the herd.

#### Understanding Herd Structure
*   The herd structure is <u>never constant</u> and is subject to continuous variation due to new births, deaths, and population mobility.
*   It includes not only the human hosts but also alternative animal hosts and insect vectors.
*   It encompasses the environmental and social factors that can either favour or inhibit the spread of an infection from host to host.

#### Herd Immunity Threshold (HIT)
It is neither possible nor necessary to achieve 100% herd immunity in a population to halt an epidemic or effectively control a disease. The **Herd Immunity Threshold (HIT)** is the specific proportion of immune individuals in a population above which a disease may no longer persist. 

The exact threshold value varies depending on the *virulence* of the disease, the *efficacy of the vaccine*, and the *contact parameter* for the population.

| Disease | Herd Immunity Threshold (HIT) |
| :--- | :--- |
| *Pertussis* | 92 – 94% |
| *Measles* | 83 – 94% |
| *Diphtheria* | 85% |
| *Smallpox* | 83 – 85% |
| *Rubella* | 80 – 85% |
| *Poliomyelitis* | 80 – 86% |
| *Mumps* | 75 – 86% |

#### Measurement of Herd Immunity
Herd immunity levels in a given population can be accurately determined and evaluated by conducting **serological surveys**.

#### Clinical and Epidemiological Relevance
*   **Protection of the Vulnerable:** An ongoing, robust immunization programme will keep the herd immunity at a very high level, establishing an umbrella of safety for infants or immunocompromised patients who cannot be vaccinated.
*   **Disease Elimination:** If a high level of herd immunity is maintained, the number of susceptible persons is reduced to a minute proportion, which can eventually lead to the geographic elimination of diseases such as diphtheria, poliomyelitis, and measles.
*   **The "Virgin" Population Risk:** When an infectious disease is introduced into a "virgin" population (one with very low or no baseline immunity), the attack and case fatality rates tend to be extremely high. A classic historical example is the severe measles epidemic in the Faroe Islands in 1854, which declined only after a protective build-up of herd immunity following the rampant natural infection.
*   **Exceptions to the Rule:** Herd immunity provides *absolutely no protection* to the individual in cases of diseases that are not transmitted from person to person, such as **Tetanus** and **Rabies**.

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
