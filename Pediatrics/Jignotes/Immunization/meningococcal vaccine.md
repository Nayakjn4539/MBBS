---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 177
---

### **Meningococcal Vaccine**

Meningococci (*[[Neisseria meningitidis]]*) are gram-negative diplococci capable of causing life-threatening epidemics of meningitis and severe [[meningococcemia]]. The meningococcal vaccine plays a crucial role in conferring specific immunity against the major disease-causing serogroups of this organism.

#### **Target Serogroups**
There are five major disease-causing serogroups of *Neisseria meningitidis* based on variations in the polysaccharide capsule. Immunity conferred by the vaccine is highly specific to the included serogroups, dictating its use during localized outbreaks.
*   **Serogroup A**
*   **Serogroup B**
*   **Serogroup C**
*   **Serogroup W135**
*   **Serogroup Y**

> **Mnemonic for Meningococcal Serogroups:**
> **A**ll **B**ad **C**apsules **W**ill **Y**ield (A, B, C, W135, Y)

#### **Types of Meningococcal Vaccines**
Vaccines are classified based on their composition and conjugation status:
1.  **Polysaccharide vaccines**: Formulated from the capsular antigens of the bacteria. 
    *   *Bivalent vaccine (A + C)*: More freely available but covers fewer strains.
    *   *Quadrivalent vaccine (A, C, Y, W135)*: Commonly used for older children and adults, especially travelers.
2.  **Conjugate vaccines**: Polysaccharide antigens are attached to a carrier protein, enhancing the immune response, especially the T-cell dependent response in infants and young children.
    *   *Quadrivalent conjugate vaccine (A, C, Y, W135)*: More expensive but highly efficacious.
    *   *Men C vaccine*: A conjugate vaccine targeting only Serogroup C.

> [!warning] Diagram Alert
> Flowchart detailing the classification of meningococcal vaccines into polysaccharide and conjugate types with their respective serogroup coverage

#### **Indications for Vaccination**
The meningococcal vaccine is not always part of universal national schedules in every country but is strongly indicated in specific clinical and epidemiological scenarios:
*   **Outbreak situations**: Administered to contacts of the patient or during regional epidemics.
*   **Immunocompromised children**: Essential for individuals with a weakened immune system.
*   **Asplenia and Splenic dysfunction**: Highly recommended for patients who have undergone [[splenectomy]] or have functional asplenia (e.g., severe [[Sickle Cell Anemia|sickle cell anemia]]) due to an increased risk of infection by encapsulated organisms.
*   **[[Complement deficiencies]]**: Children with defects in the terminal complement pathway (C5-C9) or properdin deficiency have a high susceptibility to recurrent meningococcal disease and must be vaccinated.
*   **Travel immunization**: Recommended for children and adolescents traveling to endemic zones, epidemic belts, or countries of risk (e.g., Africa, Middle East, USA, UK). A quadrivalent vaccine (A, C, W135, Y) is typically preferred for travelers.

#### **Dosage and Immunization Schedules**

**High-Risk Group Schedule (e.g., IAP Guidelines)**
For individuals residing in or traveling to high-risk areas, or those with underlying immunodeficiencies:
| Age Group | Dose and Schedule |
| :--- | :--- |
| **9 months to 23 months** | 2 doses administered 3 months apart |
| **2 years to 55 years** | Single dose |

**Adolescent Travelers (e.g., specifically to USA, UK)**
For adolescents traveling for higher education or trekking:
| Age / Scenario | Dose and Schedule |
| :--- | :--- |
| **Adolescents > 16 years** | 1 dose |
| **Specific High-Risk Adolescents** | 2 doses administered 4 weeks apart |

**Routine Schedule (UK Model)**
In countries where the Men C vaccine is part of the routine national schedule (like the UK), it is administered in a phased series to build early immunity:
*   *1st Dose*: At 3 months of age
*   *2nd Dose*: At 4 months of age
*   *Booster Dose*: At 12–13 months of age (often combined as HiB/Men C)

#### **Administration Details**
*   **Route**: Usually administered via deep intramuscular injection (IM) or subcutaneous injection (SC), depending on the specific formulation.
*   **Adverse Effects**: Mild local reactions (pain, redness at the injection site), transient fever, and irritability. Severe adverse effects like [[anaphylaxis]] are exceedingly rare.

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
