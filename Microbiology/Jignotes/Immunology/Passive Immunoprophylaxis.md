---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 413
---

# Passive Immunoprophylaxis

Passive immunoprophylaxis refers to the induction of [[passive immunity]] through the administration of preformed [[Antibody]] or [[immunoglobulins]] to a susceptible host. This method provides *immediate protection* against an infectious agent or toxin, but the immunity is *short-lived* (typically lasting days to weeks) because the host's immune system does not actively produce its own Antibody or establish immunological memory.

### Indications for Passive Immunoprophylaxis
*   **Post-exposure prophylaxis (PEP)**: For immediate protection after exposure to a virulent pathogen before the disease can establish itself (e.g., [[Rabies virus]], Hepatitis B virus).
*   **Treatment of toxin-mediated diseases**: To neutralize circulating toxins before they bind to target cells and cause irreversible damage (e.g., [[Diphtheria]], [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]], Botulism).
*   **Protection of immunocompromised patients**: For individuals with immunodeficiency disorders who cannot mount an effective immune response via active immunization (e.g., giving Varicella-zoster immune globulin to an exposed leukemic child).
*   **Insufficient time for active immunization**: When the [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] of the disease is too short to allow a vaccine to be effective on its own.

### Types of Immunobiological Preparations
1.  **Animal Antisera (Equine/Horse Sera)**
    *   Prepared by hyperimmunizing animals (like horses) and extracting the serum.
    *   **Disadvantages**: Contains foreign proteins that are liable to cause severe hypersensitivity reactions, such as serum sickness and [[anaphylaxis]]. There is also rapid immune elimination of the foreign globulins, shortening their duration of action.
2.  **Normal Human Immunoglobulin**
    *   Prepared from the pooled sera of thousands of healthy adult human donors.
    *   Contains a wide spectrum of Antibody against common infectious diseases prevalent in the region.
    *   Often used for broad passive immunisation (e.g., Hepatitis A virus, [[Measles virus]]).
3.  **Specific Human Immunoglobulin (Hyperimmune Globulin)**
    *   Derived from the plasma of human donors who have high titers of specific Antibody (either because they were recently vaccinated or recently recovered from an infection).
    *   **Advantages**: Completely free from the risk of hypersensitivity reactions like serum sickness, and the protection lasts significantly longer than animal-derived antisera because human [[Protein|proteins]] are not rapidly eliminated.
4.  **Convalescent Sera**
    *   Harvested from patients actively recovering from a specific infectious disease. 
    *   Contains high levels of disease-specific Antibody (historically used for diseases like Ebola virus disease or [[COVID-19]]).

> [!warning] Diagram Alert
> Flowchart illustrating the process of extracting preformed antibodies from a hyperimmunized donor/animal, processing them into specific immunoglobulins, and administering them into a susceptible human host, highlighting the immediate neutralization of pathogens or toxins

### Specific Agents Used in Passive Immunoprophylaxis

| Immunoglobulin / Antitoxin Preparation | Origin | Major Clinical Indications |
| :--- | :--- | :--- |
| **Diphtheria antitoxin (DAT)** | Equine | Treatment of respiratory diphtheria (neutralizes circulating diphtheria toxin). |
| **Tetanus immune globulin (TIG) / Anti-tetanus serum (ATS)** | Human / Equine | Treatment of Tetanus; Post-exposure prophylaxis for dirty wounds in unimmunized patients. |
| **Botulinum antitoxin** | Equine / Human | Treatment of botulism (neutralizes unbound [[botulinum toxin]]). |
| **Rabies immune globulin (RIG)** | Human / Equine | Post-exposure prophylaxis for severe animal bites (infiltrated locally into the wound). |
| **Hepatitis B immune globulin (HBIG)** | Human | Post-exposure prophylaxis for accidental needle-stick injuries; given to neonates born to HBsAg-positive mothers. |
| **Varicella-zoster immune globulin (VZIG)** | Human | Post-exposure prophylaxis for immunosuppressed contacts of acute [[chickenpox]] cases or newborn contacts. |
| **Cytomegalovirus immune globulin (CMV-IG)** | Human | Prophylaxis for organ transplant recipients to prevent severe cytomegalovirus infection. |
| **Anti-D immunoglobulin (RhIG)** | Human | Administered to an Rh-negative mother upon delivery of an Rh-positive baby to prevent [[hemolytic disease of the newborn]]. |

### Combined Immunization (Active + Passive)
In certain high-risk clinical scenarios, simultaneous administration of a vaccine (for [[active immunity]]) and an immunoglobulin (for passive immunity) is utilized. 
*   **Mechanism**: The immunoglobulin provides immediate, temporary protection while the vaccine stimulates the host's immune system to produce long-lasting Antibody.
*   **Protocol**: They must be injected using different syringes and at **separate anatomical sites** to prevent the preformed Antibody from neutralizing the vaccine antigens.
*   **Classic Examples**:
    *   **[[Rabies]]**: Category III animal bites require both [[Rabies vaccine]] and Rabies immune globulin.
    *   **[[Hepatitis B]]**: Neonates born to infected mothers receive both the [[Hepatitis B vaccine]] and HBIG within 12 hours of birth.
    *   **Tetanus**: Unimmunized individuals with heavily contaminated wounds receive both Tetanus toxoid and Tetanus immune globulin.

### Mnemonic
To remember the major conditions where Passive Immunoprophylaxis (Toxin neutralization or Post-exposure) is strictly indicated, remember: **"He RaTeS DiBo"**
*   **He**patitis (A & B)
*   **Ra**bies
*   **Te**tanus
*   **S**nake/Spider bite (Antivenom is a form of passive immunity)
*   **Di**phtheria
*   **Bo**tulism

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
