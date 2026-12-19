---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 412
---

# Combined Vaccines

A **combined vaccine** is an immunobiological preparation that incorporates more than one immunizing agent or [[antigen]] into a single administrative dose. These are formulated to provide simultaneous protection against multiple infectious diseases or multiple strains/serotypes of a single pathogen.

#### Core Aims and Advantages
1. **Simplification of Administration:** Reduces the number of injections required, decreasing discomfort and trauma for the patient (especially infants).
2. **Improved Compliance:** Ensures higher vaccination coverage rates by minimizing the number of clinic visits required to complete the [[National Immunization Schedule]].
3. **Logistical Efficiency:** Reduces the burden on the cold chain storage system, lowers transportation costs, and minimizes the need for multiple sterile syringes.
4. **Augmented Immunogenicity:** Certain components within the combination can act synergistically to boost the overall immune response.

#### Immunological Principles of Combination
When formulating a combined vaccine, vaccinologists must carefully balance two opposing immunological phenomena:
* **Adjuvant Effect (Enhancement):** The inclusion of one specific antigen can significantly amplify the immunogenicity of the others. 
  * *Classic Example:* In the [[DPT vaccine]], the killed pertussis component acts as an adjuvant. It stimulates the immune system to mount a much stronger and more robust antibody response to both the diphtheria toxoid and the tetanus toxoid than if they were given alone.
* **Antigenic Competition:** Conversely, if antigens are not properly balanced, the immune system's response to one or more of the antigens may be diminished. To achieve optimal efficacy, the relative proportions and the chemical nature of each antigen must be precisely calibrated to prevent competitive suppression of the humoral immune response.

> [!warning] Diagram Alert
> Flowchart illustrating the balance in combined vaccines: Proper formulation leading to synergistic adjuvant effects versus improper formulation leading to antigenic competition and diminished antibody response

#### Common Medically Important Combined Vaccines

| Vaccine Name | Composition/Target Pathogens | Type of Vaccine Components |
| :--- | :--- | :--- |
| **DPT vaccine (Triple Antigen)** | *Corynebacterium diphtheriae*, *Bordetella pertussis*, *Clostridium tetani* | Toxoids (Diphtheria, Tetanus) + Killed whole-cell bacteria (Pertussis) |
| **DTaP vaccine** | *Corynebacterium diphtheriae*, *Clostridium tetani*, *Bordetella pertussis* | Toxoids (Diphtheria, Tetanus) + Acellular pertussis antigens |
| **[[Pentavalent vaccine]]** | Diphtheria, Pertussis, Tetanus, *Haemophilus influenzae* type b (Hib), Hepatitis B | Toxoids + Killed whole-cell + Capsular polysaccharide conjugate + Recombinant surface antigen |
| **MMR vaccine** | Measles, Mumps, Rubella | Live attenuated viruses |
| **MMR-V vaccine**| Measles, Mumps, Rubella, Varicella | Live attenuated viruses |
| **Twinrix** | Hepatitis A, Hepatitis B | Inactivated virus (Hep A) + Recombinant viral antigen (Hep B) |

#### Clinical Considerations and Contraindications
* **Component-Specific Risks:** The side effects of a combined vaccine are generally dictated by its most reactogenic component. For instance, the whole-cell pertussis component in the DPT vaccine is primarily responsible for the mild fever and local inflammation seen post-vaccination.
* **Live Attenuated Combinations:** Vaccines like the MMR vaccine or MMR-V vaccine contain live attenuated viruses and are contraindicated in individuals with severe immunodeficiency disorders, malignancies, or patients currently on [[immunosuppressive therapy]] or systemic corticosteroids. They are also generally contraindicated during pregnancy.

> **Mnemonic for the components of the Pentavalent Vaccine:**
> **"PHD in TB"**
> * **P**ertussis
> * **H**ib (*Haemophilus influenzae* type b)
> * **D**iphtheria
> * **T**etanus
> * Hepatitis **B**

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
