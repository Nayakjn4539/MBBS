---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 182
---

# Combination vaccines

### Definition and Concept
Combination vaccines are defined as formulations containing more than one immunogen combined in a single physical preparation. 

The primary concept is to merge antigens into a single product to either:
*   Prevent different diseases simultaneously (e.g., [[DPT vaccine]], MMR vaccine).
*   Protect against multiple strains or serotypes of the exact same infectious disease (e.g., [[rotavirus vaccine]], [[pneumococcal vaccine]]).

These formulations are distinct from simultaneous vaccines, which involve administering completely physically separate vaccines at the same time during a clinic visit.

### Principles of Formulation
The development of combination vaccines must strictly adhere to the following principles to ensure safety and efficacy:
*   All individual components must share the same [[L-Asparaginase#Route of Administration|route of administration]].
*   The components must be compatible with a similar [[immunization schedule]].
*   The combination must *not* compromise the individual immunogenicity or efficacy of each antigen.
*   The combination must *not* increase the overall injection volume.
*   The combination must *not* compound or increase the [[Oral Contraceptive Pills#Adverse Effects|adverse effects]] of each component.

### Types of Combination Vaccines
**1. Single Pathogen Vaccines**
These formulations contain antigens protecting against multiple serotypes of a singular pathogen.
*   *Examples:* Pneumococcal vaccine, rotavirus vaccine.

**2. Multiple Pathogen Vaccines**
These formulations contain antigens targeting completely different diseases.
*   *Examples:* DPT vaccine (Diphtheria, Pertussis, Tetanus), MMR vaccine (Measles, Mumps, Rubella).

### Vaccine Nomenclature and Markers
Vaccine labels often use specific punctuation markers to indicate how the product is prepared for the end-user:
*   **Dash (-)**: Indicates the vaccine is produced in its final, ready-to-use liquid form.
*   **Slash (/)**: Indicates the product must be reconstituted by the healthcare provider before administration.

### Advantages and Disadvantages

| **Advantages** | **Disadvantages** |
| :--- | :--- |
| Decreased number of injections, resulting in reduced pain for the child and fewer syringes required. | Generally possess a shorter shelf-life. |
| Increased adherence to the immunization schedule and improved timely vaccination coverage. | May result in increased [[Hormonal Contraceptives#Side Effects\|side effects]] such as local pain or swelling. |
| Decreased time spent per immunization visit and reduction in healthcare costs (stocking and administering). | Difficult to isolate which specific component is responsible in the event of an allergic reaction. |
| Decreased burden on the cold chain storage system. | May result in the administration of an extra dose of certain antigens if individual schedules overlap. |
| Easier record keeping for healthcare workers. | May require some compromise with the ideal individual schedule of a specific antigen. |

### Commonly Used Combination Vaccines
*The Indian Academy of Pediatrics (IAP) considers all currently licensed combination vaccines to be safe and immunogenic.*

| **Vaccine Combination** | **Brand Name Examples** |
| :--- | :--- |
| DTaP | Infanrix |
| DTaP + [[Childhood Immunization Programme\|IPV]] | Quadracel |
| DTaP + IPV + Hib | Pediacel |
| DTwP + [[Hepatitis B]] + Hib | Pentavac |
| Hepatitis B + [[Hepatitis A]] | Twinrix |
| MMRV (MMR + [[HSV Infection\|Varicella]]) | ProQuad, Priorix-Tetra |

### Hexavalent Vaccines (6-in-1)
The development of hexavalent vaccines was driven by the need to routinely incorporate the Hib vaccine, [[Hepatitis B vaccine]], and [[Poliomyelitis vaccine\|Inactivated Polio Vaccine]] (IPV) into the global polio eradication strategy while minimizing injection burden.

*   **Components**: Contains antigens for Diphtheria, Tetanus, acellular Pertussis (aP), Hepatitis B, Hib, and 3 IPV antigens.
*   **Schedule**: Typically administered intramuscularly (IM) at 6, 10, and 14 weeks.
*   **Efficacy & Adverse Effects**: Demonstrates near 100% seroconversion (except pertussis at 80–90%). Local pain/redness occurs in ~30% of cases, and excessive crying in ~1%. 
*   **Limitations**: High cost and the potential for waning immunogenicity of the acellular pertussis component over time.

*Clinical Tip*: Whole-cell pertussis (DTwP) is chemically incompatible with IPV; therefore, no hexavalent vaccine containing whole-cell pertussis is commercially available. 

> **Mnemonic for Hexavalent Components:** 
> **DPT-HHI** (pronounced "DPT-Hi!")
> **D**iphtheria, **P**ertussis (acellular), **T**etanus, **H**epatitis B, **H**ib, **I**PV.

> [!warning] Diagram Alert
> Flowchart illustrating the reduction of individual injection shots from 6 separate vials down to 1 single hexavalent syringe, highlighting the impact on patient compliance and cold chain storage space.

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
