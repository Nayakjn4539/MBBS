---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 331
---

# Active Immunity

### General Concepts of Active Immunity

Active immunity is the specific reactivity induced in a host following an antigenic stimulus. Unlike passive immunity, the host's immune system is actively involved in the process, resulting in the generation of immunologically active [[T cells]], [[B cells]], and the production of specific [[Antibody]]. 

Because the host's immune apparatus is actively recruited to mount a response, active immunity requires a competent immune system; it often fails to develop effectively in individuals who are immunocompromised. 

> [!warning] Diagram Alert
> A flowchart illustrating the division of Active Immunity into two main branches: Natural Active Immunity (via infection) and Artificial Active Immunity (via vaccination), detailing the key cellular products (T cells, B cells, Antibodies).

### Classification of Active Immunity

Active immunity can be acquired through two distinct pathways:

#### 1. Natural Active Immunity
This type of immunity develops naturally following an exposure to a microbial infection. 
*   **Mechanism:** It occurs as a result of either a clinical infection (symptomatic) or a subclinical infection (asymptomatic). 
*   **Example:** Lifelong immunity developed after a natural measles virus infection.

#### 2. Artificial Active Immunity
This type of immunity is induced deliberately through medical intervention, specifically known as [[Rubella and CRS#Vaccination|vaccination]] or active immunoprophylaxis. 
*   **Mechanism:** It develops following intentional exposure to an immunogen (contained in a vaccine) that simulates a natural infection without causing the full-blown disease. 
*   **Example:** Administration of the measles vaccine to prevent future infections.

---

### Formulations for Artificial Active Immunity (Vaccines)

A vaccine is an immunobiological preparation that provides specific protection by stimulating the body's immune system to produce protective antibodies and/or an immunocompetent T cell response. 

To remember the different types of vaccine formulations used to induce artificial active immunity, use this mnemonic:
> **Mnemonic:** **L**et's **K**eep **E**very **C**hild **T**reated!
> *   **L** = **L**ive, attenuated pathogens
> *   **K** = **K**illed microorganisms
> *   **E** = microbial **E**xtracts
> *   **C** = vaccine **C**onjugates
> *   **T** = **T**oxoids

#### Detailed Breakdown of Vaccine Types

| Vaccine Formulation | Description & Mechanism | Important Clinical Notes |
| :--- | :--- | :--- |
| **Live, attenuated microorganisms** | Composed of weakened pathogens that reproduce in the recipient. They provide a robust, long-lasting immune response. | 1. **Contraindicated** in immunocompromised individuals due to the risk of disseminated infection.<br>2. Carries a small risk of reversion to a pathogenic form (e.g., vaccine-associated poliomyelitis). |
| **Killed microorganisms** | Composed of whole pathogens that have been inactivated. | Poses no risk of vaccine-associated infection, but generally elicits a weaker or shorter-lived immune response compared to live vaccines. |
| **Microbial extracts / [[Subunit vaccines]]** | Utilizes specific antigen molecules extracted from the pathogen or synthesized via recombinant DNA techniques. | Because some pathogens frequently change their antigenic determinants (e.g., [[influenza virus]]), these vaccines must be updated regularly. In some cases, multiple antigens are combined (e.g., the 23 polysaccharides in the [[pneumococcal vaccine]]). |
| **Vaccine conjugates** | Created by covalently binding a polysaccharide antigen (which normally induces a weak, T-cell independent response) to a protein antigen (e.g., diphtheria toxoid). | Produces a very robust, T cell-dependent antibody response. Highly effective for inducing immunity in infants and young children (e.g., [[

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
