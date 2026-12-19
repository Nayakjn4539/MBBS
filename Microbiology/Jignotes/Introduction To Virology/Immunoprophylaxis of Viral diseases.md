---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 174
---

### [[Immunoprophylaxis]] of Viral Diseases

Immunoprophylaxis against viral pathogens is broadly classified into active immunoprophylaxis (administration of vaccines) and [[passive immunoprophylaxis]] (administration of [[immunoglobulins]]). Protection from viral diseases relies heavily on these methods, as viral pathogens are obligate intracellular agents that utilize the host's cellular machinery, making selective antiviral chemotherapy challenging.

> [!warning] Diagram Alert
> flowchart showing the classification of viral immunoprophylaxis into active passive and combined methods with key examples

#### 1. Active Immunoprophylaxis (Viral Vaccines)
A vaccine is an immunobiological preparation containing an immunogen that stimulates the host's immune system to produce [[active immunity]] (protective [[Antibody]] and/or competent T-cell response) against a specific disease. Viral vaccines are formulated in several ways:

**A. [[Live Attenuated Vaccines]]**
*   **Preparation:** Prepared by attenuating (weakening) the live virus, mostly through serial passages in cell cultures.
*   **Mechanism:** The attenuated pathogen multiplies inside the human host and provides continuous antigenic stimulation. 
*   **Advantages:** They provide a robust, long-lasting (years to lifelong) immune response, usually after a single dose. They elicit strong [[Cell Mediated Immunity]] and, when administered orally or nasally, stimulate local [[B Cells#Mucosal Immunity|mucosal immunity]] through secretory [[IgA]] production.
*   **Disadvantages:** Potential risk of reversion to a virulent pathogenic form (e.g., vaccine-associated paralytic poliomyelitis occurs in roughly 1 per 2.4 million doses of live polio vaccine). They are absolutely contraindicated in immunocompromised individuals due to the risk of severe disseminated infection.
*   **Examples:** Sabin polio vaccine (OPV), Measles vaccine, Mumps vaccine, Rubella vaccine, Varicella-zoster vaccine, and Yellow fever 17D vaccine.

> **Mnemonic for Live Viral Vaccines:** **"LOVE MY ROMY"**
> **L**ive = **O**ral Polio, **V**aricella, **E**pidemic Influenza (nasal), **M**easles, **Y**ellow Fever, **R**ota, **O**ral Polio (repeated), **M**umps, **Y**ellow fever. 
> *(Simplified: **M**easles, **M**umps, **R**ubella, **O**ral Polio, **Y**ellow Fever, **V**aricella).*

**B. Killed Viral Vaccines (Inactivated)**
*   **Preparation:** Prepared by inactivating viruses using heat, phenol, formalin, or beta propiolactone. Ultraviolet irradiation is avoided due to the risk of multiplicity reactivation.
*   **Mechanism:** Contains intact but non-infectious viral particles that cannot multiply.
*   **Advantages:** Completely safe for immunocompromised patients, with zero risk of reverting to a virulent form.
*   **Disadvantages:** Produces a weaker or shorter-lived immune response compared to live vaccines, requiring multiple doses and subsequent booster injections. They provide little to no Cell Mediated Immunity or local mucosal immunity.
*   **Examples:** Injectable polio vaccine (Salk), [[Rabies vaccine]] (e.g., human diploid cell vaccine), [[Hepatitis A vaccine]], Kyasanur Forest Disease vaccine, and inactivated [[Influenza vaccine]].

> **Mnemonic for Killed Viral Vaccines:** **"RIP A"**
> **R**abies, **I**nfluenza (injectable), **P**olio (Salk), Hepatitis **A**.

**C. [[Subunit Vaccines]]**
*   **Preparation:** Consist of specific purified viral components (such as surface antigens) rather than the whole virus. They are frequently prepared utilizing [[DNA recombinant technology]].
*   **Mechanism:** The gene coding for the desired [[antigen]] is integrated into the chromosome of bacteria or yeast (e.g., *Saccharomyces cerevisiae*), which then produce the antigen in large quantities.
*   **Advantages:** Devoid of the local and systemic side effects associated with whole-cell or live vaccines.
*   **Examples:** [[Hepatitis B vaccine]] (contains recombinant hepatitis B surface antigen or HBsAg) and Human papillomavirus vaccine.

**D. DNA Vaccines**
*   **Mechanism:** The gene for the viral antigen is cloned into a bacterial plasmid and injected into the host. The plasmid enters the host cell nucleus as an episome and directs the synthesis of the antigenic viral protein, invoking both humoral immune response and T-cell immune response.

#### 2. Passive Immunoprophylaxis (Immunoglobulins)
[[Passive immunity]] is achieved by directly administering pre-formed Antibody to confer immediate but temporary protection. 
*   **Features:** Effective for post-exposure prophylaxis or for protecting immunocompromised patients.
*   **Sources:** Prepared from pooled normal human sera (for prevalent regional infections) or from hyperimmunized humans/animals.
*   **Common human immunoglobulins available:** 
    *   Rabies immunoglobulin (HRIG).
    *   Hepatitis B immunoglobulin (HBIG).
    *   Varicella-zoster immunoglobulin (VZIG).
    *   Measles immunoglobulin and Mumps immunoglobulin.

#### 3. Combined Immunization (Active + Passive)
Simultaneous administration of both a vaccine and an immunoglobulin is used to provide immediate passive protection while the body simultaneously develops long-term active immunity. The vaccine and immunoglobulin must be administered at different anatomical sites.
*   **Clinical Indications:** 
    *   **[[Hepatitis B]]:** Administered to neonates born to HBsAg-positive mothers or unimmunized individuals following accidental needle-stick exposure.
    *   **[[Rabies]]:** Crucial for severe (Class III) animal bites to neutralize the virus at the wound site while the Rabies vaccine stimulates long-term immunity.

---

#### Comparison of Live Attenuated vs. Killed Viral Vaccines

| Feature | Live Attenuated Vaccines | Killed Viral Vaccines |
| :--- | :--- | :--- |
| **Preparation** | Serial passages in cultures | Inactivated via formalin, phenol, or heat |
| **Host Multiplication** | Pathogen multiplies inside the host | Pathogen cannot multiply |
| **Dosing** | Usually a single dose is sufficient | Multiple doses and boosters required |
| **Duration of Immunity** | Prolonged (years to life) | Short-lived |
| **Type of Immunity** | Both humoral and Cell Mediated Immunity; stimulates IgA | Primarily humoral immune response; little cell-mediated immunity |
| **Risk in Immunocompromised** | High risk of disseminated disease; absolutely contraindicated | Safe to use |
| **Reversion to Virulence** | Possible (e.g., vaccine-associated paralytic poliomyelitis) | Zero risk |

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
