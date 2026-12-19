---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 332
---

# Passive Immunity

### General Characteristics of Passive Immunity

Passive immunity is the resistance transferred to an individual through the administration or transfer of preformed [[Antibody]]. 

*   **Source of Immunity:** The host's immune system does not actively participate; the Antibody are received passively.
*   **Onset of Action:** Provides **immediate protection** because there is no lag period required for antibody synthesis.
*   **Duration:** Protection is **short-lived** (lasting weeks to months) and gradually diminishes as the transferred immunoglobulins undergo metabolic degradation and are cleared from the body.
*   **Memory:** No immunological memory or memory cells are generated; therefore, subsequent exposure to the same [[antigen]] does not elicit a secondary immune response.

---

### Classification of Passive Immunity

Passive immunity is broadly divided into two major types based on the route of antibody acquisition:

#### 1. Natural Passive Immunity
This occurs when Antibody are transferred naturally from a mother to her offspring, providing crucial early-life defense before the infant's own immune system matures.
*   **Transplacental Transfer:** Maternal [[IgG]] (IgG) crosses the placenta during pregnancy, providing systemic protection to the fetus and newborn against common infections the mother has encountered.
*   **Breast Milk:** Secretory [[IgA]] (IgA) is transferred to the neonate via breast milk, especially the antibody-rich [[colostrum]]. This provides vital local mucosal immunity in the infant's gastrointestinal tract.

#### 2. Artificial Passive Immunity
This is induced deliberately by the parenteral administration (injection) of preformed Antibody or antisera into a susceptible host.

**Types of Preparations Used:**
*   **Normal Human Immunoglobulin:** Pooled gammaglobulin extracted from the sera of thousands of healthy adult donors. It contains a broad spectrum of antibodies against common regional infections (e.g., used for [[Hepatitis A]] prophylaxis).
*   **Hyperimmune Human Immunoglobulin:** Derived from humans who possess high titers of specific antibodies due to recent infection or hyperimmunization. 
    *   *Advantages:* Longer half-life and no risk of immune elimination compared to animal sera.
    *   *Examples:* Tetanus immune globulin (TIG), Rabies immune globulin (RIG), Hepatitis B immunoglobulin (HBIG), and Varicella-zoster immune globulin (VZIG).
*   **Heterologous Sera (Animal Antisera):** Prepared by hyperimmunizing animals (usually horses) and extracting the serum.
    *   *Disadvantages:* Being a foreign protein, animal-derived antisera can induce adverse hypersensitivity reactions, notably serum sickness or anaphylaxis.
    *   *Examples:* Equine diphtheria antitoxin, botulinum antitoxin, and equine antitetanus serum (ATS).
*   **Convalescent Sera:** Serum collected from patients actively recovering from an infectious disease, containing high levels of specific antibodies (historically used for measles and rubella).

> [!warning] Diagram Alert
> Flowchart demonstrating the transfer of maternal IgG across the placenta and IgA through breast milk, alongside a schematic of an injection of preformed antibodies for artificial passive immunity

---

### Comparison: Active vs. Passive Immunity

| Feature | [[Active Immunity]] | Passive Immunity |
| :--- | :--- | :--- |
| **Mechanism** | Produced actively by the host's immune system in response to an antigen. | Received passively by the host; host's immune system does not participate. |
| **Induction** | Infection or vaccination. | Administration of preformed Antibody or maternal transfer. |
| **Onset of Action** | Delayed (requires a lag period for antibody generation). | Immediate. |
| **Duration of Protection** | Long-lasting and highly effective. | Short-lived (weeks to months) and progressively less effective. |
| **Immunological Memory** | Present; subsequent exposure triggers a robust secondary response. | Absent; no memory cells are formed. |
| **Use in Immunodeficiency** | Generally contraindicated or ineffective in severely immunodeficient hosts. | Can be safely and effectively administered to immunodeficient hosts. |

---

### Clinical Indications for Artificial Passive Immunity

Artificial [[passive immunization]] is deployed in scenarios where immediate, life-saving neutralization of a pathogen or toxin is required. 

*   **Immediate Post-exposure Prophylaxis (PEP):** Administered after suspected exposure to severe pathogens to prevent the establishment of the disease. 
*   **Toxin Neutralization:** Crucial for diseases where pathogenesis is driven by rapid toxin binding. 
*   **Immunocompromised Hosts:** To prevent opportunistic infections (e.g., [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] immune globulin for transplant recipients).

**Simultaneous Active and Passive Immunization:**
In high-risk exposures, passive immunoglobulins provide immediate protection while a concurrently administered vaccine (given at a separate anatomical site) builds long-term active immunity. This combined approach is standard for:
*   [[Rabies]] (Category III bite exposures)
*   [[Hepatitis B]] (Needlestick injuries or neonates born to infected mothers)
*   Severe tetanus-prone wounds in unimmunized individuals.

**Mnemonic to remember key indications for Passive Immunization:**
**H**elp **R**escue **T**he **D**ying **B**oy
*   **H** = Hepatitis A & Hepatitis B
*   **R** = Rabies
*   **T** = [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]]
*   **D** = [[Diphtheria]]
*   **B** = Botulism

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
