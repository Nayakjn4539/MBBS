---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 180
---

# Dengue Vaccine

### Dengue Vaccine and Immunization Context

**Overview of the Target Disease**
*   **Etiology:** The disease is caused by the [[Dengue virus]], an RNA virus belonging to the Flaviviridae family. 
*   **Serotypes:** The virus features four distinct antigenic types or serotypes, namely DEN1, DEN2, DEN3, and DEN4. 
*   **Transmission Vector:** It is an arthropod-borne virus transmitted primarily through the bite of the Aedes aegypti mosquito. These mosquitoes are daytime biters and characteristically lay their eggs in stagnant water bodies.

**The Challenge in Vaccine Development: Pathogenesis**
Developing an effective Dengue vaccine has been historically difficult due to a unique pathophysiological response upon secondary exposure to the virus. 
*   **Infection-enhancing antibodies:** Following a primary infection with one serotype, the body produces antibodies. However, if the individual is exposed to a *different* dengue serotype later, these pre-existing antibodies do not neutralize the new virus. Instead, they act as infection-enhancing antibodies.
*   **Increased Severity:** This phenomenon leads to a much higher degree of viraemia during the second infection, resulting in a significantly more severe clinical disease.
*   **Complications:** The enhanced secondary infection strongly activates the [[complement system]] and triggers various factors that massively increase vascular permeability. This causes fluid to leak from the intravascular compartments into serous cavities, resulting in hemoconcentration, hypovolaemia, and eventually [[Dengue|Dengue shock syndrome]] (DSS).

| Infection Phase | Antibody Status | Clinical Outcome |
| :--- | :--- | :--- |
| **Primary Infection** | No pre-existing antibodies | Usually mild febrile illness or asymptomatic; body develops serotype-specific immunity. |
| **Secondary Infection** (Different Serotype) | Presence of infection-enhancing antibodies | High viraemia, increased vascular permeability, high risk of Dengue haemorrhagic fever (DHF) and Dengue shock syndrome. |

> [!warning] Diagram Alert
> Pathophysiology of Dengue Virus Antibody-Dependent Enhancement (ADE) showing primary infection antibodies facilitating secondary viral entry into macrophages

**Current Status of the Dengue Vaccine**
*   According to the provided sources, the Dengue vaccine currently falls under the category of vaccines that are actively "under investigation" and is not yet part of the standard routine immunization schedule. 
*   *(Note: The following information is from outside the provided sources and should be independently verified: While the sources state the vaccine is under investigation, recent global advancements have led to the approval of vaccines like CYD-TDV (Dengvaxia) and TAK-003 (Qdenga). Due to the risk of antibody-dependent enhancement noted above, Dengvaxia is strictly recommended only for children who have laboratory confirmation of a previous dengue infection).*

**Standard Prevention and Prophylaxis (In the Absence of Routine Vaccination)**
Since the vaccine is not universally administered in the [[Universal Immunization Program and NIS|Universal Immunization Programme]] (UIP), primary prophylaxis relies heavily on rigorous vector control and preventing mosquito bites.

1.  **Personal Protection**:
    *   Using [[insect repellants]].
    *   Wearing full-sleeve clothes to minimize exposed skin.
    *   Using bed nets for both the patient and other household members to prevent mosquitoes from biting the infected person and transmitting the virus further.
2.  **Environmental Control**:
    *   Eliminating all mosquitoes inside the house.
    *   Emptying open water containers and eliminating any stagnant water where the [[Medical Entomology Mosquitoes|Aedes aegypti]] breeds.
3.  **Supportive Care during Infection**:
    *   Preventing dehydration (caused by high fever, vomiting, and leaky capillaries) by giving plenty of fluids such as [[Acute Diarrhoeal Diseases|Oral Rehydration Solution]] (ORS), water, buttermilk, and fruit juices.
    *   Monitoring for warning signs (e.g., cold extremities, severe abdominal pain, persistent vomiting, mucosal bleeding) especially when the temperature begins to decline.

**Mnemonic for Dengue Prevention:**
To remember the key non-vaccine preventive steps against Dengue, use the mnemonic **BITE**:
*   **B**ed nets should be used.
*   **I**nsect repellants to be applied.
*   **T**hrow away/Empty open water containers.
*   **E**xposed skin should be covered (full sleeves).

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
