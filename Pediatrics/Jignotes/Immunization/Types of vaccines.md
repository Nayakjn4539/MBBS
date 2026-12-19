---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 158
---

### Types of Vaccines

Vaccines are artificial means of inducing immunity against an infectious agent. They are broadly classified based on the nature of the antigen preparation.

> [!warning] Diagram Alert
> flowchart showing the classification of vaccines into live attenuated, killed, toxoids, subunit, recombinant, and conjugate types

#### 1. [[Live Attenuated Vaccines]]
In this type of vaccine, the pathogenic microorganisms are subjected to processes that attenuate (weaken) their disease-causing capabilities while preserving their immunity-generating components. 
*   After administration, the microorganisms multiply in the recipient, generating an immune response highly similar to a natural infection. 
*   They provide long-lasting immunological memory without the routine need for boosters (except for OPV, where multiple doses increase gut uptake).
*   *Examples:* [[BCG vaccine|Bacille Calmette-Guérin vaccine]] (BCG), [[Poliomyelitis|Oral polio vaccine]] (OPV), Measles vaccine, Mumps vaccine, Rubella vaccine (MMR), [[Varicella vaccine]], and [[Rotavirus vaccine]].

> **Mnemonic to remember common Live Vaccines:** 
> **R**omeo **M**eets **M**y **R**adiant **V**alentine **B**y **O**rbiting
> (**R**otavirus, **M**easles, **M**umps, **R**ubella, **V**aricella, **B**CG, **O**PV)

#### 2. Killed Vaccines (Inactivated Vaccines)
The whole infectious agent is killed artificially (using heat, chemicals, or radiation) and formulated into a suitable vaccine. 
*   Since the organism cannot replicate, they possess lower immunogenicity compared to live vaccines. 
*   They often require [[adjuvants]] to produce local inflammation and recruit [[dendritic cells]]. 
*   Multiple doses (boosters) are required to sustain antibody titers.
*   *Examples:* Whole cell pertussis vaccine (wP), Inactivated polio vaccine (IPV), [[Hepatitis A vaccine]] (killed form preferred), [[Rabies vaccine]], and Typhoid polysaccharide vaccine.

> **Mnemonic to remember common Killed Vaccines:**
> **RIP Always**
> (**R**abies, **I**PV, **P**ertussis whole-cell, Hepatitis **A**)

#### 3. Toxoids
These are detoxified bacterial exotoxins. The toxic effects are neutralized, but the immunogenic properties remain, stimulating the formation of a specific antitoxin in the recipient.
*   *Examples:* Tetanus toxoid (TT), Diphtheria toxoid (DT).

#### 4. [[Subunit Vaccines]]
Instead of the entire microbe, these vaccines utilize only a specific part (or antigen) of the microorganism that has the capability to generate an effective immune response. 
*   *Examples:* [[Bordetella Pertussis|Acellular pertussis vaccine]] (aP), Vi antigen typhoid vaccine.

#### 5. Recombinant Vaccines
These are synthesized using a nonpathogenic organism engineered to carry immunogenic components of the pathogenic organism via recombinant DNA technology.
*   **Standard Recombinant:** e.g., [[Hepatitis B vaccine]] (surface antigen produced by yeast).
*   **Live Attenuated Vector Vaccines:** A pathogen’s antigenic peptides are incorporated into a harmless carrier virus or bacteria.
*   **Chimeric Vaccines:** Genes from the target pathogen are substituted for similar genes in a safe but closely related organism.
*   **DNA Vaccines:** A DNA plasmid encodes a viral gene that is expressed inside the cells of the immunized animal/human.

#### 6. Conjugate Vaccines
Pure polysaccharide antigens primarily activate B-cells independently of T-cells, which results in a poor immune response in children under 2 years of age (immature marginal zones). To overcome this, the polysaccharide is conjugated with a protein carrier (like diphtheria toxoid or tetanus toxoid).
*   This conversion to a T-cell dependent response leads to prolonged immunological memory, high antibody titers, and reduced mucosal carriage of the pathogen.
*   *Examples:* Pneumococcal conjugate vaccine (PCV), Hemophilus influenzae type b vaccine (Hib), Typhoid conjugate vaccine (TCV).

#### 7. [[Combination Vaccines]]
A vaccine containing more than one immunogen merged into a single preparation to prevent different diseases or protect against multiple strains of the same infectious disease.
*   **Single pathogen (multiple strains):** [[Pneumococcal vaccine]], Rotavirus vaccine.
*   **Multiple pathogens:** [[DPT vaccine]], MMR vaccine, [[Pentavalent vaccine]], Hexavalent vaccine.
*   *Advantages:* Decreased number of injections, reduced pain, increased adherence to the immunization schedule, decreased cold chain burden, and easier record-keeping.
*   *Disadvantages:* Shorter shelf-life, possible increased local site pain/swelling, and inflexibility if one component causes an allergic reaction.

---

### Comparison between Live and Killed Vaccines

The structural and physiological differences between live and killed vaccines dictate their clinical utility, dosing, and contraindications.

| Feature | Live Attenuated Vaccines | Killed Vaccines |
| :--- | :--- | :--- |
| **Immunogenicity** | Higher | Lower |
| **Primary Immune Response** | Activation of [[innate immunity]] (skin/mucosal barriers, phagocytes). Multifocal [[lymph node]] activation due to microbial dissemination. | Limited activation of innate immunity. Only local and unilateral lymph node activation. Require adjuvants. |
| **Site of Administration** | Not strictly important. | Significant; the intramuscular (IM) route is well-vascularized and thus commonly used. |
| **Immunological Interference** | May occur unless administered on the same day or spaced exactly 4 weeks apart. | Usually does not occur; multiple killed vaccines can be administered at different sites simultaneously. |
| **Immunological Memory** | Present; routine boosters generally not needed. | Absent; requires repeated booster doses to maintain immunity. |
| **Maternal Antibody Interference** | Susceptible, but generally less affected once infant reaches scheduled age. | High interference with maternal antibodies. |
| **Conjugation** | Not required. | May be conjugated with a polysaccharide antigen or a protein to activate T-cell dependent response. |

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
