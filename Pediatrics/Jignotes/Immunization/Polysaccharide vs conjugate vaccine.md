---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 159
---

# Polysaccharide vs conjugate vaccine

### Polysaccharide Vaccines vs. Conjugate Vaccines

#### Immunological Basis
*   **Polysaccharide Vaccines**: These vaccines consist of the purified polysaccharide capsule of the target pathogen. They induce a **T-cell independent immune response**. The antigens directly stimulate [[B lymphocytes]] without the help of T-helper cells. This leads to a limited immune response that produces primarily IgM antibodies with no immunological memory. Because children under 2 years of age have an immature immune system (specifically immaturity of the marginal zones of the [[spleen]]) and delayed development of T-independent responses, these vaccines are highly ineffective in this age group.
*   **Conjugate Vaccines**: These vaccines are created by covalently attaching a weak polysaccharide antigen to a highly immunogenic protein carrier (such as diphtheria toxoid or tetanus toxoid). This conjugation process converts the antigen into a **T-cell dependent antigen**. The protein carrier is recognized by T-helper cells, which then provide activation signals to the B lymphocytes. This leads to isotype switching (producing high-affinity IgG antibodies) and the generation of long-lasting memory B cells. As a result, these vaccines are highly effective even in young infants.

> [!warning] Diagram Alert
> flowchart comparing the immunological mechanisms of polysaccharide vaccines versus conjugate vaccines showing T-cell independent and T-cell dependent pathways

#### Key Differences

| Feature | Polysaccharide Vaccines | Conjugate Vaccines |
| :--- | :--- | :--- |
| **Target Age Group** | Effective only in children > 2 years and adults | Highly effective in infants (< 2 years) and older individuals |
| **Immune Response Type** | T-cell independent immune response | T-cell dependent immune response |
| **Antibody Isotype** | Predominantly IgM antibodies, decreased IgG antibodies | Predominantly IgG antibodies |
| **Immunological Memory** | Absent (Not boostable) | Present (Strong booster effect upon revaccination) |
| **Cellular Immunity** | Negative | Positive |
| **Nasopharyngeal Carriage** | Poor reduction (does not reduce mucosal carriage) | Very good reduction (induces local [[B Cells#Mucosal Immunity\|mucosal immunity]]) |
| **Herd Immunity** | No | Yes (due to decreased transmission and shedding) |
| **Efficacy** | Lower efficacy (~60%) | Higher efficacy (70-98%) |

#### Examples in Clinical Practice

**1. [[Pneumococcal Vaccine]]**
*   **Pneumococcal Polysaccharide Vaccine (PPV23)**: Contains 23 serotypes. Used as a single dose in high-risk children > 2 years of age (e.g., children with asplenia, [[HIV  AIDS|HIV infection]], or [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]). It does not reduce mucosal *Streptococcus pneumoniae* carriage, making it less effective against [[acute otitis media]].
*   **Pneumococcal Conjugate Vaccine (PCV10 / PCV13)**: Contains 10 or 13 serotypes conjugated to a protein carrier (like diphtheria toxoid or *[[Haemophilus influenzae]]* protein). Administered routinely in infancy (e.g., at 6, 10, and 14 weeks). It provides a prolonged immunological response, prevents invasive pneumococcal disease, and significantly reduces nasopharyngeal carriage, leading to high herd immunity.

**2. [[Typhoid Vaccine]]**
*   **Vi capsular polysaccharide vaccine**: Minimum age of administration is 2 years. Requires revaccination every 3 years due to a lack of immunological memory. Efficacy is around 60%.
*   **Typhoid conjugate vaccine (TCV)**: Conjugated with tetanus toxoid (e.g., Typbar-TCV). Can be safely administered from 6 months of age onwards. Provides higher antibody titers, long-term efficacy, and currently, no routine revaccination is recommended. 

**3. [[Meningococcal Vaccine]]**
*   Available as both unconjugated bivalent/quadrivalent polysaccharide vaccines (used mainly in outbreak situations for older children and adults) and conjugated forms which provide superior, long-lasting immunity in younger populations.

**4. *Haemophilus influenzae type b* (HiB) Vaccine**
*   Available exclusively as a **HiB conjugate vaccine** (often administered as part of the [[pentavalent vaccine]] or hexavalent vaccine). Administered starting at 6 weeks of age, it has drastically reduced the incidence of HiB meningitis and [[acute epiglottitis]] worldwide.

#### Mnemonic
To remember the major targets for **Conjugate Vaccines** against encapsulated organisms, use the mnemonic **"PH.D. M.D."**:
*   **P** = **Pneumococcal conjugate vaccine**
*   **H** = **Haemophilus influenzae type b** (HiB)
*   **D** = **Diphtheria toxoid** (often used as the carrier protein)
*   **M** = **Meningococcal conjugate vaccine**
*   **D** = **Typhoid conjugate vaccine** (disease caused by *Salmonella typhi*, which has a Vi polysaccharide capsule)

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
